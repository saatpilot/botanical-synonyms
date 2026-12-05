<?php

/**
 * @package     SaatPilot.Site
 * @subpackage  mod_saatpilot_synonyms
 *
 * @copyright   (C) 2026 SaatPilot (Steffen Bauer), https://www.saatpilot.de
 * @license     GNU General Public License version 2 or later; see LICENSE.txt
 */

defined('_JEXEC') or die;

use Joomla\CMS\Extension\Service\Provider\Module as ModuleServiceProvider;
use Joomla\CMS\Extension\Service\Provider\ModuleDispatcherFactory as ModuleDispatcherFactoryServiceProvider;
use Joomla\DI\Container;
use Joomla\DI\ServiceProviderInterface;

return new class () implements ServiceProviderInterface {
    /**
     * Registers the service provider with a DI container.
     *
     * @param   Container  $container  The DI container.
     *
     * @return  void
     */
    public function register(Container $container): void
    {
        $container->registerServiceProvider(new ModuleDispatcherFactoryServiceProvider('\\SaatPilot\\Module\\BotanicalSynonyms'));
        $container->registerServiceProvider(new ModuleServiceProvider());
    }
};
