<?php

$EM_CONF[$_EXTKEY] = [
    'title' => 'SaatPilot Botanical Synonyms',
    'description' => 'Plugin and Fluid ViewHelper that show the accepted name, status, family, synonyms (Catalogue of Life) and English common names (GBIF) of scientific plant names. By SaatPilot, online seed shop: https://www.saatpilot.de',
    'category' => 'plugin',
    'author' => 'Steffen Bauer',
    'author_email' => 'info@saatpilot.de',
    'author_company' => 'SaatPilot',
    'state' => 'stable',
    'version' => '1.1.0',
    'constraints' => [
        'depends' => [
            'typo3' => '12.4.0-13.99.99',
            'extbase' => '12.4.0-13.99.99',
            'fluid' => '12.4.0-13.99.99',
        ],
        'conflicts' => [],
        'suggests' => [],
    ],
    'autoload' => [
        'psr-4' => [
            'SaatPilot\\SaatpilotSynonyms\\' => 'Classes/',
        ],
    ],
];
