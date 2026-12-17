# Absenden serverseitig nachstellen

**Inhalt:** Wann · Snippet · Bedingungen (Conditionals) umbauen

## Wann

Ein Formular laesst sich nicht absenden, die Seite meldet nur „Bitte korrigiere die
Fehler, bevor du das Formular sendest", und admin-ajax liefert `required-error` fuer
ein Feld, das laut Backend kein Pflichtfeld ist. Dann entscheidet nicht die
gespeicherte Einstellung, sondern das, was Plugins beim Absenden daraus machen -
allen voran Conditional Logic.

Das Snippet laeuft durch dieselben Filter wie ein echtes Absenden
(`ninja_forms_submit_data`, dann je Feld `ninja_forms_pre_validate_field_settings`),
aber **ohne Actions**: kein Eintrag, keine Mail an Kunde oder Empfaenger. Damit ist
es auch auf Live unbedenklich. Ein echter `nf_ajax_submit` loest dagegen alle
E-Mail-Actions des Formulars aus.

Bekannter Ausloeser: Conditionals 3.1.6 wertet am Server jede Regel mit
„irgendeine trifft zu" und mehreren Vergleichen als erfuellt und setzt deren
`set_required` durch. Details und betroffene Sites im Infra-Wiki
(`/wiki query "Conditionals 3.1.6"`).

## Snippet

Szenarien als Feld-Key-Praefix → Wert. Die Basiswerte muessen alle uebrigen
Pflichtfelder fuellen, sonst meldet jedes Szenario dieselben Fehler. Werte fuer
Listenfelder sind die Options-**Werte**, nicht die Labels
(Felder-Dump laut SKILL.md Abschnitt 3).

```php
<?php
// nf-sim-submit.php <form_id>
//   wp eval-file nf-sim-submit.php <form_id> --url=<subsite>
$form_id = intval( $args[0] );
$c = WPN_Helper::get_nf_cache( $form_id );
$ids = [];
foreach ( $c['fields'] as $f ) $ids[ $f['settings']['key'] ] = $f['id'];
$id = function ( $prefix ) use ( $ids ) {
	foreach ( $ids as $key => $fid ) if ( strpos( $key, $prefix ) === 0 ) return $fid;
	exit( "Feld-Key $prefix nicht gefunden\n" );
};

$base = [ 'firstname' => 'Max', 'lastname' => 'Mustermann', 'email' => 'max@example.org' ];
$scenarios = [
	'Standard'          => [],
	'Option ausgewaehlt' => [ 'anzahl' => '1', 'jahrgang-1' => '2015' ],
];

foreach ( $scenarios as $name => $values ) {
	$fields = [];
	foreach ( $c['fields'] as $f ) $fields[ $f['id'] ] = [ 'id' => $f['id'], 'value' => '' ];
	foreach ( $base + $values as $prefix => $v ) $fields[ $id( $prefix ) ]['value'] = $v;

	apply_filters( 'ninja_forms_submit_data', [ 'id' => $form_id, 'settings' => $c['settings'], 'fields' => $fields ] );

	$errors = [];
	foreach ( $c['fields'] as $f ) {
		$s = array_merge( $f['settings'], [ 'id' => $f['id'], 'value' => $fields[ $f['id'] ]['value'] ] );
		$s = apply_filters( 'ninja_forms_pre_validate_field_settings', $s );
		if ( ! empty( $s['required'] ) && ( $s['value'] === '' || $s['value'] === null ) ) {
			$errors[] = $f['id'] . ' ' . $f['settings']['key'];
		}
	}
	echo str_pad( $name, 22 ) . ': ' . ( $errors ? 'Pflichtfehler ' . implode( ', ', $errors ) : 'OK' ) . "\n";
}
```

Die Szenarien in **einem** Lauf sind unabhaengig: Conditionals baut seine
Feldsammlung bei jedem `ninja_forms_submit_data` neu auf.

Pflicht und Sichtbarkeit sind damit belegt, Format-Pruefungen (E-Mail, Zahl,
`invalid-option` bei Listen) nicht. Die zeigt nur ein echtes Absenden.

## Bedingungen umbauen

Die Regeln liegen im Formular-Setting `conditions` (Array mit `connector`, `when`,
`then`, `else`). Ein Umbau laeuft wie jeder Write in SKILL.md Abschnitt 4:
Export als Backup, Write ueber die Model-API, Cache in einem **frischen** Prozess
neu bauen, danach Seiten-Cache leeren und das Snippet oben erneut laufen lassen.

```php
<?php
$form  = Ninja_Forms()->form( $form_id )->get();
$conds = $form->get_setting( 'conditions' );
// ... $conds anpassen, z.B. connector 'any' -> 'all', when-Liste ersetzen
$form->update_setting( 'conditions', $conds );
$form->save();
```

Jeder Eintrag in `when` braucht `connector` (`AND` bei `all`, `OR` bei `any`),
`key`, `comparator` (`equal`, `notequal`, `greater`, …), `value`, `type` (`field`)
und `modelType` (`when`). Vergleichswerte fuer Listenfelder aus den Optionen des
Felds nehmen, nicht abschreiben: der Wert einer Platzhalter-Option („bitte
auswaehlen") unterscheidet sich zwischen Kopien desselben Formulars.
