<?php

/**
 * @package     SaatPilot.Site
 * @subpackage  mod_saatpilot_synonyms
 *
 * @copyright   (C) 2026 SaatPilot (Steffen Bauer), https://www.saatpilot.de
 * @license     GNU General Public License version 2 or later; see LICENSE.txt
 */

namespace SaatPilot\Module\BotanicalSynonyms\Site\Dispatcher;

use Joomla\CMS\Dispatcher\AbstractModuleDispatcher;
use Joomla\CMS\Language\Text;
use Joomla\CMS\Session\Session;
use SaatPilot\Module\BotanicalSynonyms\Site\Helper\SynonymsHelper;

\defined('_JEXEC') or die;

/**
 * Dispatcher of the botanical synonyms module.
 */
class Dispatcher extends AbstractModuleDispatcher
{
    /**
     * Returns the layout data.
     *
     * @return  array
     */
    protected function getLayoutData(): array
    {
        $data = parent::getLayoutData();
        $params = $data['params'];
        $input = $this->getApplication()->getInput();
        $moduleId = (int) $this->module->id;

        $language = (string) $params->get('label_language', 'auto');
        if ($language === 'auto') {
            $language = \SaatPilot\BotanicalSynonyms\Formatter::normalizeLang($this->getApplication()->getLanguage()->getTag());
        }

        $name = trim((string) $params->get('name', ''));
        $fixed = $name !== '';
        $submitted = false;
        $error = '';
        $resultHtml = '';

        if (!$fixed && $input->getMethod() === 'POST' && $input->post->getInt('saatpilot_module') === $moduleId) {
            $submitted = true;
            if (!Session::checkToken('post')) {
                $error = Text::_('JINVALID_TOKEN_NOTICE');
            } else {
                $name = trim($input->post->getString('saatpilot_name', ''));
            }
        }

        if (($fixed || ($submitted && $error === '')) && $name !== '') {
            if (mb_strlen($name) < 5) {
                $error = Text::_('MOD_SAATPILOT_SYNONYMS_TOO_SHORT');
            } else {
                try {
                    $resultHtml = SynonymsHelper::render(
                        $name,
                        (string) $params->get('mode', 'both'),
                        $language,
                        (int) $params->get('limit', 0)
                    );
                } catch (\Throwable $exception) {
                    $error = Text::_('MOD_SAATPILOT_SYNONYMS_FAILED');
                }
            }
        }

        $data['fixed'] = $fixed;
        $data['name'] = $name;
        $data['error'] = $error;
        $data['resultHtml'] = $resultHtml;
        $data['moduleId'] = $moduleId;

        return $data;
    }
}
