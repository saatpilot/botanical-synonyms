<?php
/**
 * Uninstall: remove the plugin option.
 *
 * @package SaatPilot_Botanical_Synonyms
 */

defined( 'WP_UNINSTALL_PLUGIN' ) || exit;

delete_option( 'spbs_settings' );
