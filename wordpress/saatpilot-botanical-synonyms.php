<?php
/**
 * Plugin Name:       SaatPilot Botanical Synonyms
 * Plugin URI:        https://github.com/saatpilot/botanical-synonyms
 * Description:       Detects scientific plant names in your posts and shows the accepted name, family, all known synonyms (Catalogue of Life) or English common names (GBIF) in a small popover. Includes the [saatpilot_plant] shortcode.
 * Version:           1.1.0
 * Requires at least: 6.0
 * Requires PHP:      7.4
 * Author:            SaatPilot
 * Author URI:        https://www.saatpilot.de
 * License:           GPL-2.0-or-later
 * License URI:       https://www.gnu.org/licenses/gpl-2.0.html
 * Text Domain:       saatpilot-botanical-synonyms
 * Domain Path:       /languages
 *
 * @package SaatPilot_Botanical_Synonyms
 */

defined( 'ABSPATH' ) || exit;

/**
 * Load translations. English strings in the source are the fallback.
 */
function spbs_load_textdomain() {
	load_plugin_textdomain( 'saatpilot-botanical-synonyms', false, dirname( plugin_basename( __FILE__ ) ) . '/languages' );
}
add_action( 'init', 'spbs_load_textdomain' );

define( 'SPBS_VERSION', '1.1.0' );
define( 'SPBS_OPTION', 'spbs_settings' );
define( 'SPBS_URL', plugin_dir_url( __FILE__ ) );

/**
 * Default settings.
 *
 * @return array
 */
function spbs_default_settings() {
	return array(
		'auto_markup'  => 1,
		'selector'     => '.entry-content, .wp-block-post-content, article, main',
		'display_mode' => 'synonyms',
		'language'     => 'auto',
		'credit'       => 0,
	);
}

/**
 * Current settings merged with defaults.
 *
 * @return array
 */
function spbs_get_settings() {
	$saved = get_option( SPBS_OPTION, array() );
	return wp_parse_args( is_array( $saved ) ? $saved : array(), spbs_default_settings() );
}

/**
 * Sanitize settings from the options form.
 *
 * @param mixed $input Raw input.
 * @return array
 */
function spbs_sanitize_settings( $input ) {
	$input    = is_array( $input ) ? $input : array();
	$defaults = spbs_default_settings();
	$modes    = array( 'synonyms', 'vernacular', 'both' );
	$langs    = array( 'auto', 'en', 'de', 'fr', 'es', 'it', 'nl' );
	$selector = isset( $input['selector'] ) ? sanitize_text_field( wp_unslash( $input['selector'] ) ) : $defaults['selector'];
	$selector = preg_replace( '/[^A-Za-z0-9_\-\.#,:\s\[\]="\'>~+*()]/', '', $selector );
	return array(
		'auto_markup'  => empty( $input['auto_markup'] ) ? 0 : 1,
		'selector'     => '' === trim( $selector ) ? $defaults['selector'] : $selector,
		'display_mode' => ( isset( $input['display_mode'] ) && in_array( $input['display_mode'], $modes, true ) ) ? $input['display_mode'] : $defaults['display_mode'],
		'language'     => ( isset( $input['language'] ) && in_array( $input['language'], $langs, true ) ) ? $input['language'] : $defaults['language'],
		'credit'       => empty( $input['credit'] ) ? 0 : 1,
	);
}

/**
 * Register front-end assets.
 */
function spbs_register_assets() {
	wp_register_style( 'spbs-frontend', SPBS_URL . 'assets/css/frontend.css', array(), SPBS_VERSION );
	wp_register_script( 'spbs-genera', SPBS_URL . 'assets/js/plant-genera.js', array(), SPBS_VERSION, true );
	wp_register_script( 'spbs-core', SPBS_URL . 'assets/js/core.js', array(), SPBS_VERSION, true );
	wp_register_script( 'spbs-frontend', SPBS_URL . 'assets/js/frontend.js', array( 'spbs-core' ), SPBS_VERSION, true );

	$settings = spbs_get_settings();
	$config   = array(
		'autoMarkup'  => (bool) $settings['auto_markup'],
		'selector'    => $settings['selector'],
		'displayMode' => $settings['display_mode'],
		'language'    => $settings['language'],
		'credit'      => (bool) $settings['credit'],
	);
	wp_add_inline_script( 'spbs-core', 'window.spbsConfig = ' . wp_json_encode( $config ) . ';', 'before' );
	if ( ! $settings['auto_markup'] ) {
		// Shortcode-only mode: the large genus list is not needed, a non-empty placeholder enables click handling.
		wp_add_inline_script( 'spbs-core', 'window.SAATPILOT_GENERA = window.SAATPILOT_GENERA || "-";', 'before' );
	}
}
add_action( 'wp_enqueue_scripts', 'spbs_register_assets', 5 );

/**
 * Enqueue the assets.
 */
function spbs_enqueue() {
	$settings = spbs_get_settings();
	if ( $settings['auto_markup'] ) {
		wp_enqueue_script( 'spbs-genera' );
	}
	wp_enqueue_style( 'spbs-frontend' );
	wp_enqueue_script( 'spbs-frontend' );
}

/**
 * Load on single posts/pages when auto markup is on.
 */
function spbs_maybe_enqueue() {
	$settings = spbs_get_settings();
	/**
	 * Filter whether plant-name markup runs on the current request.
	 *
	 * @param bool $enabled Default: true on singular views when auto markup is enabled.
	 */
	$enabled = apply_filters( 'spbs_auto_markup_enabled', $settings['auto_markup'] && is_singular() );
	if ( $enabled ) {
		spbs_enqueue();
	}
}
add_action( 'wp_enqueue_scripts', 'spbs_maybe_enqueue', 20 );

/**
 * Shortcode [saatpilot_plant name="Nepeta cataria"]catnip[/saatpilot_plant].
 *
 * @param array|string $atts    Attributes.
 * @param string|null  $content Enclosed text.
 * @return string
 */
function spbs_shortcode( $atts, $content = null ) {
	$atts    = shortcode_atts( array( 'name' => '' ), $atts, 'saatpilot_plant' );
	$content = is_string( $content ) ? trim( wp_strip_all_tags( $content ) ) : '';
	$name    = trim( sanitize_text_field( '' !== $atts['name'] ? $atts['name'] : $content ) );
	if ( '' === $name ) {
		return '';
	}
	$label = '' !== $content ? $content : $name;
	spbs_enqueue();
	return sprintf(
		'<span class="saatpilot-taxon" role="button" tabindex="0" data-saatpilot-name="%1$s" data-saatpilot-display="%2$s"><em>%3$s</em></span>',
		esc_attr( $name ),
		esc_attr( $label ),
		esc_html( $label )
	);
}
add_shortcode( 'saatpilot_plant', 'spbs_shortcode' );

/**
 * Settings page registration.
 */
function spbs_admin_init() {
	register_setting(
		'spbs_settings_group',
		SPBS_OPTION,
		array(
			'type'              => 'array',
			'sanitize_callback' => 'spbs_sanitize_settings',
			'default'           => spbs_default_settings(),
		)
	);
}
add_action( 'admin_init', 'spbs_admin_init' );

/**
 * Add the options page.
 */
function spbs_admin_menu() {
	add_options_page(
		__( 'Botanical Synonyms', 'saatpilot-botanical-synonyms' ),
		__( 'Botanical Synonyms', 'saatpilot-botanical-synonyms' ),
		'manage_options',
		'saatpilot-botanical-synonyms',
		'spbs_render_settings_page'
	);
}
add_action( 'admin_menu', 'spbs_admin_menu' );

/**
 * Settings link on the plugins screen.
 *
 * @param array $links Links.
 * @return array
 */
function spbs_action_links( $links ) {
	$url = admin_url( 'options-general.php?page=saatpilot-botanical-synonyms' );
	array_unshift( $links, '<a href="' . esc_url( $url ) . '">' . esc_html__( 'Settings', 'saatpilot-botanical-synonyms' ) . '</a>' );
	return $links;
}
add_filter( 'plugin_action_links_' . plugin_basename( __FILE__ ), 'spbs_action_links' );

/**
 * Render the settings page.
 */
function spbs_render_settings_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$s     = spbs_get_settings();
	$name  = SPBS_OPTION;
	$modes = array(
		'synonyms'   => __( 'Synonyms', 'saatpilot-botanical-synonyms' ),
		'vernacular' => __( 'English common names', 'saatpilot-botanical-synonyms' ),
		'both'       => __( 'Both', 'saatpilot-botanical-synonyms' ),
	);
	$langs = array(
		'auto' => __( 'Automatic (site language)', 'saatpilot-botanical-synonyms' ),
		'en'   => __( 'English', 'saatpilot-botanical-synonyms' ),
		'de'   => __( 'German', 'saatpilot-botanical-synonyms' ),
		'fr'   => __( 'French', 'saatpilot-botanical-synonyms' ),
		'es'   => __( 'Spanish', 'saatpilot-botanical-synonyms' ),
		'it'   => __( 'Italian', 'saatpilot-botanical-synonyms' ),
		'nl'   => __( 'Dutch', 'saatpilot-botanical-synonyms' ),
	);
	?>
	<div class="wrap">
		<h1><?php echo esc_html( get_admin_page_title() ); ?></h1>
		<form method="post" action="options.php">
			<?php settings_fields( 'spbs_settings_group' ); ?>
			<table class="form-table" role="presentation">
				<tr>
					<th scope="row"><?php esc_html_e( 'Automatic markup', 'saatpilot-botanical-synonyms' ); ?></th>
					<td><label><input type="checkbox" name="<?php echo esc_attr( $name ); ?>[auto_markup]" value="1" <?php checked( 1, (int) $s['auto_markup'] ); ?> /> <?php esc_html_e( 'Detect scientific plant names on single posts and pages', 'saatpilot-botanical-synonyms' ); ?></label></td>
				</tr>
				<tr>
					<th scope="row"><label for="spbs-selector"><?php esc_html_e( 'Content area (CSS selector)', 'saatpilot-botanical-synonyms' ); ?></label></th>
					<td><input type="text" class="regular-text code" id="spbs-selector" name="<?php echo esc_attr( $name ); ?>[selector]" value="<?php echo esc_attr( $s['selector'] ); ?>" />
					<p class="description"><?php esc_html_e( 'The first element matching this selector is scanned for plant names.', 'saatpilot-botanical-synonyms' ); ?></p></td>
				</tr>
				<tr>
					<th scope="row"><label for="spbs-mode"><?php esc_html_e( 'Popover shows', 'saatpilot-botanical-synonyms' ); ?></label></th>
					<td><select id="spbs-mode" name="<?php echo esc_attr( $name ); ?>[display_mode]">
					<?php foreach ( $modes as $value => $label ) : ?>
						<option value="<?php echo esc_attr( $value ); ?>" <?php selected( $s['display_mode'], $value ); ?>><?php echo esc_html( $label ); ?></option>
					<?php endforeach; ?>
					</select></td>
				</tr>
				<tr>
					<th scope="row"><label for="spbs-lang"><?php esc_html_e( 'Popover language', 'saatpilot-botanical-synonyms' ); ?></label></th>
					<td><select id="spbs-lang" name="<?php echo esc_attr( $name ); ?>[language]">
					<?php foreach ( $langs as $value => $label ) : ?>
						<option value="<?php echo esc_attr( $value ); ?>" <?php selected( $s['language'], $value ); ?>><?php echo esc_html( $label ); ?></option>
					<?php endforeach; ?>
					</select></td>
				</tr>
				<tr>
					<th scope="row"><?php esc_html_e( 'Credit link', 'saatpilot-botanical-synonyms' ); ?></th>
					<td><label><input type="checkbox" name="<?php echo esc_attr( $name ); ?>[credit]" value="1" <?php checked( 1, (int) $s['credit'] ); ?> /> <?php esc_html_e( 'Show a small "SaatPilot" credit link in the popover (off by default)', 'saatpilot-botanical-synonyms' ); ?></label></td>
				</tr>
			</table>
			<p><?php esc_html_e( 'Shortcode:', 'saatpilot-botanical-synonyms' ); ?> <code>[saatpilot_plant name="Nepeta cataria"]catnip[/saatpilot_plant]</code></p>
			<p class="description"><?php esc_html_e( 'When a visitor clicks a plant name, only that name is sent from the visitor\'s browser to api.catalogueoflife.org and api.gbif.org. See the plugin readme for details.', 'saatpilot-botanical-synonyms' ); ?></p>
			<?php submit_button(); ?>
		</form>
	</div>
	<?php
}
