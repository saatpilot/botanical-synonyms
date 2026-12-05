.. include:: /Includes.rst.txt

.. _start:

==============================
SaatPilot Botanical Synonyms
==============================

:Extension key: saatpilot_synonyms
:Package name: saatpilot/typo3-botanical-synonyms
:Version: 1.0.0
:Language: en
:Author: Steffen Bauer / SaatPilot (https://www.saatpilot.de)
:License: MIT

Shows the accepted name, status, family, synonyms (Catalogue of Life) and English common names (GBIF) of
scientific plant names. Provides a content element plugin with a search form and a Fluid ViewHelper.

.. contents:: Table of contents
   :local:

Installation
============

.. code-block:: bash

   composer require saatpilot/typo3-botanical-synonyms

Without Composer, install the extension from the TYPO3 Extension Repository. The PHP library is bundled.
The plugin needs the TypoScript rendering definition of content elements (static template
*Fluid Styled Content*).

Plugin
======

Create a new content element, open the *Plugins* tab and choose *Botanical synonyms lookup (SaatPilot)*.
In the plugin settings you can choose what to show, limit the number of synonyms, set the label language
or enter a fixed plant name. With a fixed name, the plugin shows the result directly instead of a form.

ViewHelper
==========

The ViewHelper is available in every Fluid template under the namespace :html:`sp`:

.. code-block:: html

   <sp:synonyms name="Nepeta cataria" />
   <sp:synonyms name="{product.latinName}" mode="synonyms" limit="10" lang="de" />

Arguments: :html:`name` (required), :html:`mode` (:html:`both`, :html:`synonyms`, :html:`vernacular`),
:html:`lang` (:html:`en`, :html:`de`), :html:`limit` (0 = all).

Privacy
=======

Only the plant name is sent to api.catalogueoflife.org and api.gbif.org. Results are cached in the TYPO3
cache :php:`saatpilot_synonyms` for 30 days.
