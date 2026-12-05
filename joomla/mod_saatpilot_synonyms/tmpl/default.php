<?php

/**
 * @package     SaatPilot.Site
 * @subpackage  mod_saatpilot_synonyms
 *
 * @copyright   (C) 2026 SaatPilot (Steffen Bauer), https://www.saatpilot.de
 * @license     GNU General Public License version 2 or later; see LICENSE.txt
 */

defined('_JEXEC') or die;

use Joomla\CMS\HTML\HTMLHelper;
use Joomla\CMS\Language\Text;
use Joomla\CMS\Uri\Uri;

/** @var \Joomla\CMS\WebAsset\WebAssetManager $wa */
$wa = $app->getDocument()->getWebAssetManager();
$wa->getRegistry()->addExtensionRegistryFile('mod_saatpilot_synonyms');
$wa->useStyle('mod_saatpilot_synonyms.style');

$inputId = 'saatpilot-name-' . $moduleId;
?>
<div class="mod-saatpilot-synonyms saatpilot-syn">
    <?php if (!$fixed) : ?>
        <form action="<?php echo htmlspecialchars(Uri::getInstance()->toString(['path', 'query']), ENT_QUOTES, 'UTF-8'); ?>" method="post" class="saatpilot-syn-form">
            <label for="<?php echo $inputId; ?>"><?php echo Text::_('MOD_SAATPILOT_SYNONYMS_LABEL'); ?></label>
            <input type="text" class="form-control" id="<?php echo $inputId; ?>" name="saatpilot_name" maxlength="180" required
                value="<?php echo htmlspecialchars($name, ENT_QUOTES, 'UTF-8'); ?>"
                placeholder="<?php echo htmlspecialchars(Text::_('MOD_SAATPILOT_SYNONYMS_PLACEHOLDER'), ENT_QUOTES, 'UTF-8'); ?>">
            <input type="hidden" name="saatpilot_module" value="<?php echo (int) $moduleId; ?>">
            <button type="submit" class="btn btn-primary"><?php echo Text::_('MOD_SAATPILOT_SYNONYMS_SUBMIT'); ?></button>
            <?php echo HTMLHelper::_('form.token'); ?>
        </form>
    <?php endif; ?>
    <?php if ($error !== '') : ?>
        <p class="saatpilot-syn-error alert alert-danger"><?php echo htmlspecialchars($error, ENT_QUOTES, 'UTF-8'); ?></p>
    <?php endif; ?>
    <?php if ($resultHtml !== '') : ?>
        <?php echo $resultHtml; // Escaped by SaatPilot\BotanicalSynonyms\Formatter::html() ?>
    <?php endif; ?>
</div>
