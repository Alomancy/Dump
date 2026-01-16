#!/usr/bin/env python3
"""
WordPress Security Scanner - WordPress installation detection and fingerprinting
Migrated to Python 3 with enhanced error handling and functionality

WARNING: This tool is for authorized security testing only.
Use only on systems you own or have permission to test.
"""

import urllib.request
import urllib.error
import re
import sys
import argparse
from urllib.parse import urljoin


# HTTP status codes indicating successful detection
SUCCESS_CODES = [200, 302, 403, 406]


def wget(url, timeout=10, headers=None):
    """
    Retrieve a webpage via its URL and return its contents

    Args:
        url (str): The URL to fetch
        timeout (int): Request timeout in seconds
        headers (dict): Optional custom headers

    Returns:
        tuple: (content, status_code) or (None, None) on error
    """
    print(f'[*] Fetching: {url}')

    try:
        if headers is None:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
            }

        request = urllib.request.Request(url, headers=headers)

        with urllib.request.urlopen(request, timeout=timeout) as response:
            page = response.read().decode('utf-8', errors='ignore')
            return page, response.getcode()

    except urllib.error.HTTPError as e:
        if e.code in SUCCESS_CODES:
            # Some endpoints return 403 but still exist
            return None, e.code
        print(f'[!] HTTP Error {e.code}: {e.reason}')
        return None, None
    except urllib.error.URLError as e:
        print(f'[!] URL Error: {e.reason}')
        return None, None
    except Exception as e:
        print(f'[!] Unexpected error: {e}')
        return None, None


def find_wordpress(web_page):
    """Find WordPress references in the page"""
    print('\n[Type: WordPress Detection]')

    if not web_page:
        print('[!] No content to analyze')
        return []

    try:
        content = re.findall(r'wordpress', web_page, re.IGNORECASE)
        unique_content = list(set(content))

        print(f'[+] {len(unique_content)} WordPress references found')
        if unique_content:
            print('    WordPress installation detected!')

        return unique_content

    except Exception as e:
        print(f'[!] Error: {e}')
        return []


def find_wpcontent(web_page):
    """Find wp-content directory references"""
    print('\n[Type: /wp-content/ Detection]')

    if not web_page:
        print('[!] No content to analyze')
        return []

    try:
        content = re.findall(r'/wp-content/[^\s\'"<>]*', web_page)
        unique_content = sorted(set(content))

        print(f'[+] {len(unique_content)} wp-content references found')
        for item in unique_content[:10]:  # Limit output
            print(f'    {item}')
        if len(unique_content) > 10:
            print(f'    ... and {len(unique_content) - 10} more')

        return unique_content

    except Exception as e:
        print(f'[!] Error: {e}')
        return []


def find_wpinclude(web_page):
    """Find wp-includes directory references"""
    print('\n[Type: /wp-includes/ Detection]')

    if not web_page:
        print('[!] No content to analyze')
        return []

    try:
        content = re.findall(r'/wp-includes/[^\s\'"<>]*', web_page)
        unique_content = sorted(set(content))

        print(f'[+] {len(unique_content)} wp-includes references found')
        for item in unique_content[:10]:  # Limit output
            print(f'    {item}')
        if len(unique_content) > 10:
            print(f'    ... and {len(unique_content) - 10} more')

        return unique_content

    except Exception as e:
        print(f'[!] Error: {e}')
        return []


def find_license(url, timeout=10):
    """Check for WordPress license file"""
    print('\n[Type: License File Detection]')

    try:
        license_url = urljoin(url, '/license.txt')
        content, code = wget(license_url, timeout)

        if content:
            wordpress_refs = re.findall(r'WordPress', content)
            if wordpress_refs:
                print(f'[+] WordPress license file found')
                print(f'    {len(wordpress_refs)} WordPress references in license')
                return True
        else:
            print('[!] License file not found')

        return False

    except Exception as e:
        print(f'[!] Error: {e}')
        return False


def find_wpadmin(url, timeout=10):
    """Check for WordPress admin panel"""
    print('\n[Type: WP-Admin Detection]')

    try:
        admin_url = urljoin(url, '/wp-admin/')
        content, code = wget(admin_url, timeout)

        if code in SUCCESS_CODES:
            print(f'[+] WordPress admin panel detected (HTTP {code})')
            return True
        else:
            print('[!] Admin panel not found')
            return False

    except Exception as e:
        print(f'[!] Error: {e}')
        return False


def find_wplogin(url, timeout=10):
    """Check for WordPress login page and extract version info"""
    print('\n[Type: WP-Login Detection]')

    try:
        login_url = urljoin(url, '/wp-login.php')
        content, code = wget(login_url, timeout)

        if code in SUCCESS_CODES:
            print(f'[+] WordPress login page detected (HTTP {code})')

            if content:
                # Extract WordPress version from CSS/JS references
                wpversion = re.findall(r'ver=([0-9]+\.[0-9]+\.?[0-9]*)', content)
                if wpversion:
                    unique_versions = sorted(set(wpversion))
                    print(f'[+] {len(unique_versions)} version references found:')
                    for ver in unique_versions:
                        print(f'    Version: {ver}')

                # Extract plugin information
                plugins = re.findall(r'/wp-content/plugins/([^/\'"]+)', content)
                if plugins:
                    unique_plugins = sorted(set(plugins))
                    print(f'[+] {len(unique_plugins)} plugins detected:')
                    for plugin in unique_plugins[:10]:
                        print(f'    Plugin: {plugin}')
                    if len(unique_plugins) > 10:
                        print(f'    ... and {len(unique_plugins) - 10} more')

            return True
        else:
            print('[!] Login page not found')
            return False

    except Exception as e:
        print(f'[!] Error: {e}')
        return False


def find_wptrackback(url, timeout=10):
    """Check for WordPress trackback functionality"""
    print('\n[Type: wp-trackback.php Detection]')

    try:
        trackback_url = urljoin(url, '/wp-trackback.php')
        content, code = wget(trackback_url, timeout)

        if code in SUCCESS_CODES:
            print(f'[+] WordPress trackback detected (HTTP {code})')
            return True
        else:
            print('[!] Trackback not found')
            return False

    except Exception as e:
        print(f'[!] Error: {e}')
        return False


def get_version(url, timeout=10):
    """Extract WordPress version from readme.html"""
    print('\n[Type: Version from readme.html]')

    try:
        readme_url = urljoin(url, '/readme.html')
        content, code = wget(readme_url, timeout)

        if content:
            match = re.findall(r'Version ([0-9]+\.[0-9]+\.?[0-9]*)', content)
            if match:
                print(f'[+] WordPress version found:')
                for version in set(match):
                    print(f'    Version: {version}')
                return match[0]
            else:
                print('[!] Version not found in readme.html')
        else:
            print('[!] readme.html not found')

        return None

    except Exception as e:
        print(f'[!] Error: {e}')
        return None


def meta_generator(web_page):
    """Extract version info from meta generator tags"""
    print('\n[Type: Meta Generator Detection]')

    if not web_page:
        print('[!] No content to analyze')
        return []

    try:
        # Look for WordPress generator meta tags
        generators = re.findall(r'<meta[^>]*name=["\']generator["\'][^>]*content=["\'](.*?)["\']', web_page, re.IGNORECASE)
        if not generators:
            generators = re.findall(r'<meta[^>]*content=["\'](.*?)["\'][^>]*name=["\']generator["\']', web_page, re.IGNORECASE)

        if generators:
            print(f'[+] {len(generators)} generator tag(s) found:')
            for gen in generators:
                print(f'    {gen}')
                # Extract version if present
                version = re.findall(r'([0-9]+\.[0-9]+\.?[0-9]*)', gen)
                if version:
                    print(f'    Extracted version: {version[0]}')
            return generators
        else:
            print('[!] No generator meta tags found')
            return []

    except Exception as e:
        print(f'[!] Error: {e}')
        return []


def main():
    """Main function with argument parsing"""
    parser = argparse.ArgumentParser(
        description='WordPress Security Scanner - Detection and Fingerprinting Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 wptest.py https://example.com
  python3 wptest.py https://wordpress.org --timeout 15

WARNING: Use only on systems you own or have permission to test.
        """
    )

    parser.add_argument(
        'url',
        nargs='?',
        default='http://www.puntocreativo.com.gt',
        help='Target URL to scan'
    )

    parser.add_argument(
        '--timeout',
        type=int,
        default=10,
        help='Request timeout in seconds (default: 10)'
    )

    args = parser.parse_args()

    # Ensure URL has a scheme
    url = args.url
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    print('=' * 70)
    print('WordPress Security Scanner')
    print('=' * 70)
    print(f'Target: {url}')
    print(f'Timeout: {args.timeout}s')
    print('=' * 70)
    print('\nWARNING: Ensure you have permission to scan this target')
    print('=' * 70)

    try:
        # Fetch main page
        web_page, code = wget(url, args.timeout)

        if web_page is None and code is None:
            print('\n[!] Failed to fetch target URL. Exiting.')
            return 1

        # Run all detection functions
        results = {}

        if web_page:
            results['wordpress'] = find_wordpress(web_page)
            results['wpcontent'] = find_wpcontent(web_page)
            results['wpinclude'] = find_wpinclude(web_page)
            results['meta_gen'] = meta_generator(web_page)

        results['license'] = find_license(url, args.timeout)
        results['admin'] = find_wpadmin(url, args.timeout)
        results['login'] = find_wplogin(url, args.timeout)
        results['trackback'] = find_wptrackback(url, args.timeout)
        results['version'] = get_version(url, args.timeout)

        # Summary
        print('\n' + '=' * 70)
        print('SCAN SUMMARY')
        print('=' * 70)

        indicators_found = sum([
            bool(results.get('wordpress')),
            bool(results.get('wpcontent')),
            bool(results.get('wpinclude')),
            results.get('license', False),
            results.get('admin', False),
            results.get('login', False),
        ])

        print(f'WordPress indicators found: {indicators_found}/6')

        if indicators_found >= 2:
            print('\n[+] CONCLUSION: WordPress installation detected')
        elif indicators_found >= 1:
            print('\n[?] CONCLUSION: Possible WordPress installation')
        else:
            print('\n[-] CONCLUSION: No WordPress installation detected')

        print('=' * 70)

        return 0

    except KeyboardInterrupt:
        print('\n[!] Scan cancelled by user')
        return 1
    except Exception as e:
        print(f'\n[!] Fatal error: {e}')
        return 1


if __name__ == '__main__':
    sys.exit(main())
