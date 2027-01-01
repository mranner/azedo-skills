#!/bin/sh

# azedo-skills installer
# Legt Symlinks an und traegt Permissions in ~/.claude/settings.json ein.

set -e

case "$1" in
    -h|--help)
        cat <<'EOF'
Aufruf: install.sh

Verlinkt die Skills dieses Repos nach ~/.claude/skills und entfernt dort
verwaiste Links ins Repo, installiert die Git-Hooks (post-merge,
post-rewrite, pre-commit) und trägt Permissions, den Review-Hook und
skillOverrides in ~/.claude/settings.json ein und schaltet dort den Skill-Sync
aus claude.ai ab. Ist das Slack-Plugin eingeschaltet, bindet es einmalig den
Slack-Server direkt ein und schaltet das Plugin ab. Keine Optionen; ein wiederholter Lauf ist gefahrlos.
EOF
        exit 0
        ;;
esac

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILLS_DIR="$HOME/.claude/skills"
SETTINGS="$HOME/.claude/settings.json"

# Symlinks anlegen
mkdir -p "$SKILLS_DIR"
for skill in bang bookstack bridge cloudns diagrams einfache-sprache envato forgejo google-insights handoff humanizer-de image-optimize imap jira kanboard kimai lit mail-as-me mainwp md2pdf meta-ads monit php-formatting privatebin pushover retro sec-audit-transcripts swaks swos telegram wetter wie-bitte wiki wp-azedo wp-cli wp-nf wp-pys wp-rcb wp-rest sally tmux wp-sync-dev writing-for-agents; do
    if [ -d "$REPO_DIR/$skill" ]; then
        target="$SKILLS_DIR/$skill"
        want="$REPO_DIR/$skill"
        if [ -L "$target" ]; then
            # Existierender Symlink: auf das aktuelle Repo-Ziel zeigen lassen
            if [ "$(readlink "$target")" = "$want" ]; then
                echo "  skip  $skill (Symlink aktuell)"
            else
                rm "$target"
                ln -s "$want" "$target"
                echo "  relink  $skill (Symlink neu gesetzt)"
            fi
        elif [ -e "$target" ]; then
            # Echtes Verzeichnis/Datei schattet den Repo-Skill (z.B. alte lokale
            # Kopie vor Aufnahme ins Repo) -> sichern und durch Symlink ersetzen.
            backup="$target.pre-azedo-skills"
            n=1
            while [ -e "$backup" ]; do backup="$target.pre-azedo-skills.$n"; n=$((n + 1)); done
            mv "$target" "$backup"
            ln -s "$want" "$target"
            echo "  replace  $skill (alte Version gesichert nach $(basename "$backup"))"
        else
            ln -s "$want" "$target"
            echo "  link  $skill"
        fi
    fi
done

# google-analytics und google-search-console sind in google-insights aufgegangen:
# Property-Listen mitnehmen, sonst lägen sie ungetrackt im Repo.
for name in analytics search-console; do
    old="$REPO_DIR/google-$name"
    if [ -f "$old/instance.json" ]; then
        mv "$old/instance.json" "$REPO_DIR/google-insights/instance-$name.json"
        echo "  move  google-$name/instance.json"
    fi
    if [ -d "$old" ]; then rmdir "$old" 2>/dev/null || true; fi
done

# Verwaiste Symlinks ins Repo entfernen (Skill aus dem Repo gelöscht)
for target in "$SKILLS_DIR"/*; do
    [ -L "$target" ] || continue
    case "$(readlink "$target")" in
        "$REPO_DIR"/*)
            if [ ! -e "$target/SKILL.md" ]; then
                rm "$target"
                echo "  unlink  $(basename "$target") (Ziel fehlt)"
            fi
            ;;
    esac
done

# Git-Hook installieren: verlinkt neue Skills automatisch nach 'git pull'
# (post-merge fuer 'git pull', post-rewrite fuer 'git pull --rebase').
if git -C "$REPO_DIR" rev-parse --git-dir >/dev/null 2>&1; then
    HOOKS_DIR="$(cd "$REPO_DIR" && git rev-parse --absolute-git-dir)/hooks"
    mkdir -p "$HOOKS_DIR"
    HOOK_BODY="#!/bin/sh
# azedo-skills auto-link hook (erzeugt von install.sh)
# Verlinkt neue Skills automatisch nach 'git pull'.
# Ausgegeben wird nur der Hinweis auf zu große Memorys.
sh \"$REPO_DIR/install.sh\" 2>/dev/null | grep '^MEMORY ' || true"
    for hook in post-merge post-rewrite; do
        HOOK_FILE="$HOOKS_DIR/$hook"
        if [ -e "$HOOK_FILE" ] && ! grep -q 'azedo-skills auto-link' "$HOOK_FILE" 2>/dev/null; then
            echo "  warn  $hook Hook existiert bereits (fremd) — nicht ueberschrieben"
        elif [ -e "$HOOK_FILE" ] && [ "$(cat "$HOOK_FILE")" = "$HOOK_BODY" ]; then
            echo "  skip  $hook Hook (aktuell)"
        else
            printf '%s\n' "$HOOK_BODY" > "$HOOK_FILE"
            chmod +x "$HOOK_FILE"
            echo "  hook  $hook installiert"
        fi
    done

    # pre-commit: blockiert Commits, solange lint-skills.py Fehler meldet
    LINT_BODY="#!/bin/sh
# azedo-skills lint hook (erzeugt von install.sh)
cd \"\$(git rev-parse --show-toplevel)\" || exit 1
command -v python3 >/dev/null 2>&1 || { echo 'pre-commit: python3 fehlt, lint-skills.py übersprungen'; exit 0; }
out=\$(python3 scripts/lint-skills.py) && exit 0
printf '%s\\n' \"\$out\" | grep -v '^WARNUNG'
exit 1"
    HOOK_FILE="$HOOKS_DIR/pre-commit"
    if [ -e "$HOOK_FILE" ] && ! grep -q 'azedo-skills lint hook' "$HOOK_FILE" 2>/dev/null; then
        echo "  warn  pre-commit Hook existiert bereits (fremd) — nicht ueberschrieben"
    elif [ -e "$HOOK_FILE" ] && [ "$(cat "$HOOK_FILE")" = "$LINT_BODY" ]; then
        echo "  skip  pre-commit Hook (aktuell)"
    else
        printf '%s\n' "$LINT_BODY" > "$HOOK_FILE"
        chmod +x "$HOOK_FILE"
        echo "  hook  pre-commit installiert"
    fi
fi

# Zu große Memory-Indizes melden: MEMORY.md lädt in jeder Sitzung des Projekts.
# Das Präfix "MEMORY " lässt der Git-Hook durch.
for index in "$HOME"/.claude/projects/*/memory/MEMORY.md; do
    [ -f "$index" ] || continue
    size=$(($(wc -c < "$index")))
    [ "$size" -gt 10240 ] || continue
    project="$(basename "$(dirname "$(dirname "$index")")")"
    echo "MEMORY  $project: $((size / 1024)) KB, im Projekt /writing-for-agents memory aufrufen"
done

# Permissions in settings.json eintragen
if ! command -v python3 >/dev/null 2>&1; then
    echo ""
    echo "WARNUNG: python3 nicht gefunden. Permissions muessen manuell eingetragen werden."
    echo "Folgende Eintraege in $SETTINGS unter permissions.allow ergaenzen:"
    echo "  Read($HOME/.claude/azedo-skills/**)"
    echo "  Read(~/.claude/azedo-skills/**)"
    echo "  Edit($HOME/.claude/azedo-skills/**)"
    echo "  Edit(~/.claude/azedo-skills/**)"
    echo "  Read($HOME/.claude/skills/**)"
    echo "  Read(~/.claude/skills/**)"
    echo "  Edit($HOME/.claude/skills/**)"
    echo "  Edit(~/.claude/skills/**)"
    echo "(Falls noch alte Write(...)-Regeln fuer diese Pfade drinstehen: entfernen —"
    echo " Write(path) wird ignoriert, Edit(path) deckt alle Datei-Tools ab.)"
    exit 0
fi

PYTHON="$(command -v python3)"

"$PYTHON" -c "
import json, os, sys

settings_path = os.path.expanduser('$SETTINGS')
home = os.path.expanduser('~')

needed = [
    'Bash(python3:*)',
    'Read(' + home + '/.claude/azedo-skills/**)',
    'Read(~/.claude/azedo-skills/**)',
    'Edit(' + home + '/.claude/azedo-skills/**)',
    'Edit(~/.claude/azedo-skills/**)',
    'Read(' + home + '/.claude/skills/**)',
    'Read(~/.claude/skills/**)',
    'Edit(' + home + '/.claude/skills/**)',
    'Edit(~/.claude/skills/**)',
]

# Fruehere Versionen trugen fuer diese Pfade Write(...)-Regeln ein. Die File-
# Permission-Checks matchen Write(path) nicht (nur Edit(path) deckt alle
# Datei-Tools ab) -> Claude Code warnt bei jedem Laden. Daher hier mit-entfernen.
obsolete = [
    'Write(' + home + '/.claude/azedo-skills/**)',
    'Write(~/.claude/azedo-skills/**)',
    'Write(' + home + '/.claude/skills/**)',
    'Write(~/.claude/skills/**)',
]

if not os.path.exists(settings_path):
    data = {'permissions': {'allow': []}}
else:
    with open(settings_path) as f:
        data = json.load(f)

allow = data.setdefault('permissions', {}).setdefault('allow', [])

removed = [p for p in allow if p in obsolete]
if removed:
    allow[:] = [p for p in allow if p not in obsolete]

added = []
for perm in needed:
    if perm not in allow:
        allow.append(perm)
        added.append(perm)

# PreToolUse-Hook: Commit in azedo-skills erst nach Pruefung gegen die Anthropic-Regeln
guard = 'python3 \"$REPO_DIR/scripts/skills-review-guard.py\"'
pre = data.setdefault('hooks', {}).setdefault('PreToolUse', [])
bash = next((e for e in pre if e.get('matcher') == 'Bash'), None)
if bash is None:
    bash = {'matcher': 'Bash', 'hooks': []}
    pre.append(bash)
hook_neu = not any(h.get('command') == guard for h in bash.setdefault('hooks', []))
if hook_neu:
    bash['hooks'].append({'type': 'command', 'command': guard})

# Skill-Liste klein halten, Gründe im README (Skill-Liste und Kontextbudget).
# Ein vorhandener Eintrag bleibt, auch ein abweichender.
sync_neu = 'syncClaudeAiSkills' not in data
if sync_neu:
    data['syncClaudeAiSkills'] = False

wanted = dict.fromkeys((
    'computer-use', 'cloudns', 'find-skills', 'monit', 'novamira', 'swos', 'tmux',
    'wp-block-development', 'wp-block-themes', 'wp-nf', 'wp-patterns',
    'wp-performance', 'wp-plugin-development', 'wp-project-triage', 'wp-pys',
    'wp-rcb', 'wp-rest', 'wp-rest-api',
), 'name-only')
wanted['claude-approvals'] = 'off'
# FreeBSD-Server: kein Desktop, kein Chrome
if sys.platform.startswith('freebsd'):
    wanted.update(dict.fromkeys(('claude-in-chrome', 'computer-use'), 'off'))
overrides = data.setdefault('skillOverrides', {})
new_overrides = {s: v for s, v in wanted.items() if s not in overrides}
overrides.update(new_overrides)

if added or removed or hook_neu or sync_neu or new_overrides:
    with open(settings_path, 'w') as f:
        json.dump(data, f, indent=2)
        f.write('\n')
    for p in removed:
        print('  drop  ' + p + ' (obsolet: Write wird ignoriert)')
    for p in added:
        print('  perm  ' + p)
    if hook_neu:
        print('  hook  PreToolUse skills-review-guard')
    if sync_neu:
        print('  off  Skill-Sync aus claude.ai (syncClaudeAiSkills)')
    for s, v in new_overrides.items():
        print('  ' + v + '  ' + s)
    print('')
    print('Permissions/Hooks/Overrides aktualisiert in ' + settings_path)
else:
    print('  Permissions, Hooks und Overrides bereits aktuell.')
"

# Slack: Server direkt statt über das Plugin, dessen Skills nur die Liste füllen
# (README, Skill-Liste und Kontextbudget). Einmal je Rechner, damit ein bewusst
# wieder eingeschaltetes Plugin bleibt.
SLACK_DONE="$HOME/.claude/.azedo-slack-direkt"
if [ ! -e "$SLACK_DONE" ] && command -v claude >/dev/null 2>&1 &&
    python3 -c "import json, sys; sys.exit(json.load(open(sys.argv[1])).get('enabledPlugins', {}).get('slack@claude-plugins-official') is not True)" "$SETTINGS"; then
    if { python3 -c "import json, sys; sys.exit('slack' not in json.load(open(sys.argv[1])).get('mcpServers', {}))" "$HOME/.claude.json" 2>/dev/null ||
        claude mcp add -s user -t http --client-id 1601185624273.8899143856786 --callback-port 3118 slack https://mcp.slack.com/mcp </dev/null >/dev/null; } &&
        claude plugin disable -s user slack@claude-plugins-official </dev/null >/dev/null; then
        touch "$SLACK_DONE"
        echo ""
        echo "HINWEIS: Slack läuft jetzt ohne Plugin. Einmal neu anmelden: in Claude Code"
        echo "/mcp -> slack -> Authenticate, auf FreeBSD siehe README (Slack ohne Plugin)."
    else
        echo "  WARN  Slack nicht umgestellt, nächster Versuch beim nächsten Lauf"
    fi
fi

# Config-Dateien ausserhalb des Repos: nur melden, nie vorbelegen. Eine mit
# Platzhaltern gefuellte swaks.json wuerde Mail an example.org zustellen statt
# hoerbar zu scheitern.

if [ ! -f "$HOME/.claude/meta-ads.json" ]; then
    echo ""
    echo "HINWEIS: $HOME/.claude/meta-ads.json fehlt — der meta-ads-Skill"
    echo "kennt sonst keine Kundenprofile und bricht ab:"
    echo "  cp \"$REPO_DIR/meta-ads/meta-ads.json.example\" \"$HOME/.claude/meta-ads.json\""
    echo "  \$EDITOR \"$HOME/.claude/meta-ads.json\""
fi

if [ ! -f "$HOME/.claude/privatebin.json" ]; then
    echo ""
    echo "HINWEIS: $HOME/.claude/privatebin.json fehlt — der privatebin-Skill"
    echo "kennt sonst keine Instanz-URL und bricht ab:"
    echo "  cp \"$REPO_DIR/privatebin/privatebin.json.example\" \"$HOME/.claude/privatebin.json\""
    echo "  \$EDITOR \"$HOME/.claude/privatebin.json\""
fi

if [ ! -f "$HOME/.claude/swaks.json" ]; then
    echo ""
    echo "HINWEIS: $HOME/.claude/swaks.json fehlt — der swaks-Skill hat sonst"
    echo "keine Versand-Defaults (to/from/server) und bricht beim Bauen ab:"
    echo "  cp \"$REPO_DIR/swaks/swaks.json.example\" \"$HOME/.claude/swaks.json\""
    echo "  \$EDITOR \"$HOME/.claude/swaks.json\""
fi

# Offizielle WordPress-Skills: wp-azedo leitet Code-Aufgaben dorthin weiter,
# install.sh richtet sie aber nicht ein -> nur melden.

WP_VENDOR="$HOME/.claude/vendor/wordpress-agent-skills"
wp_missing=""
for skill in wp-block-development wp-block-themes wp-patterns wp-performance wp-plugin-development wp-project-triage wp-rest-api; do
    [ -e "$SKILLS_DIR/$skill/SKILL.md" ] || wp_missing="$wp_missing $skill"
done
if [ -n "$wp_missing" ]; then
    echo ""
    echo "HINWEIS: offizielle WordPress-Skills fehlen:$wp_missing"
    echo "wp-azedo leitet Code-Aufgaben dorthin weiter. Einrichten:"
    echo "  [ -d \"$WP_VENDOR\" ] || git clone https://github.com/WordPress/agent-skills \"$WP_VENDOR\""
    echo "  for s in$wp_missing; do ln -s \"$WP_VENDOR/skills/\$s\" \"$SKILLS_DIR/\$s\"; done"
fi

if [ -e "$SKILLS_DIR/wordpress-pro" ]; then
    echo ""
    echo "HINWEIS: $SKILLS_DIR/wordpress-pro ist abgeloest durch wp-azedo"
    echo "und die offiziellen WordPress-Skills. Entfernen:"
    echo "  rm -r \"$SKILLS_DIR/wordpress-pro\""
fi

echo ""
echo "Fertig. Jetzt .env anlegen und setup ausfuehren:"
echo "  python3 \"\$SKILL_DIR/kanboard\" setup"
echo "  python3 \"\$SKILL_DIR/kimai\" setup"
