#!/usr/bin/env python3
"""
WordPress Vulnerability Database API Client
Query the WPVulnDB API for WordPress vulnerability information

Enhanced with error handling, flexibility, and removed lib.utils dependency
"""

import json
import sys
import argparse
import urllib.request
import urllib.error
from typing import Dict, List, Optional


def get_vulnerabilities(version: str, timeout: int = 10) -> Optional[Dict]:
    """
    Fetch vulnerabilities for a specific WordPress version

    Args:
        version (str): WordPress version (e.g., '4.3' or '43')
        timeout (int): Request timeout in seconds

    Returns:
        dict: Parsed JSON response with vulnerability data, or None on error
    """
    # Clean version string - remove dots if needed for API
    version_clean = version.replace('.', '')

    # WPVulnDB API endpoint (Note: this API may have changed or been deprecated)
    url = f'https://wpvulndb.com/api/v2/wordpresses/{version_clean}'

    print(f'[*] Querying WordPress Vulnerability Database...')
    print(f'[*] Version: {version}')
    print(f'[*] URL: {url}')

    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/json'
        }

        request = urllib.request.Request(url, headers=headers)

        with urllib.request.urlopen(request, timeout=timeout) as response:
            content = response.read().decode('utf-8')
            print('[+] Successfully fetched vulnerability data\n')
            return json.loads(content)

    except urllib.error.HTTPError as e:
        print(f'[!] HTTP Error {e.code}: {e.reason}')
        if e.code == 404:
            print(f'[!] WordPress version {version} not found in database')
        return None
    except urllib.error.URLError as e:
        print(f'[!] URL Error: {e.reason}')
        print('[!] Could not connect to WPVulnDB API')
        return None
    except json.JSONDecodeError as e:
        print(f'[!] JSON parsing error: {e}')
        return None
    except Exception as e:
        print(f'[!] Unexpected error: {e}')
        return None


def display_vulnerabilities(data: Dict, verbose: bool = False) -> int:
    """
    Display vulnerability information from API response

    Args:
        data (dict): Parsed JSON response
        verbose (bool): Show detailed information

    Returns:
        int: Number of vulnerabilities found
    """
    if not data:
        print('[!] No data to display')
        return 0

    total_vulns = 0

    for version_key, version_data in data.items():
        print('=' * 70)
        print(f'WordPress Version: {version_key}')
        print('=' * 70)

        if 'vulnerabilities' not in version_data:
            print('[!] No vulnerability data found for this version')
            continue

        vulnerabilities = version_data['vulnerabilities']
        total_vulns = len(vulnerabilities)

        print(f'\n[+] Total Vulnerabilities: {total_vulns}\n')

        for idx, vuln in enumerate(vulnerabilities, 1):
            print(f'\n--- Vulnerability #{idx} ---')

            # Display title
            if 'title' in vuln:
                print(f'Title: {vuln["title"]}')

            # Display vulnerability type
            if 'vuln_type' in vuln:
                print(f'Type: {vuln["vuln_type"]}')

            # Display created date
            if 'created_at' in vuln:
                print(f'Discovered: {vuln["created_at"]}')

            # Display updated date
            if 'updated_at' in vuln:
                print(f'Updated: {vuln["updated_at"]}')

            # Display fixed in version
            if 'fixed_in' in vuln:
                if vuln['fixed_in']:
                    print(f'Fixed in: {vuln["fixed_in"]}')
                else:
                    print('Fixed in: Not yet fixed')

            # Display references
            if 'references' in vuln and verbose:
                refs = vuln['references']
                if refs.get('url'):
                    print('\nReferences:')
                    for url in refs['url']:
                        print(f'  - {url}')

                if refs.get('cve'):
                    print('\nCVEs:')
                    for cve in refs['cve']:
                        print(f'  - {cve}')

            # If verbose, show full vulnerability data
            if verbose:
                print('\nFull Data:')
                print(json.dumps(vuln, indent=2))

            print('-' * 70)

    return total_vulns


def main():
    """Main function with argument parsing"""
    parser = argparse.ArgumentParser(
        description='WordPress Vulnerability Database API Client',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 WPVulnAPI.py 4.3
  python3 WPVulnAPI.py 5.0 --verbose
  python3 WPVulnAPI.py 6.1.1 --timeout 15

Note: The WPVulnDB API may have been deprecated or moved.
Alternative APIs: https://wpscan.com/api
        """
    )

    parser.add_argument(
        'version',
        nargs='?',
        default='4.3',
        help='WordPress version to query (default: 4.3)'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Show detailed vulnerability information'
    )

    parser.add_argument(
        '--timeout',
        type=int,
        default=10,
        help='Request timeout in seconds (default: 10)'
    )

    parser.add_argument(
        '--json',
        action='store_true',
        help='Output raw JSON data'
    )

    args = parser.parse_args()

    print('=' * 70)
    print('WordPress Vulnerability Database API Client')
    print('=' * 70)
    print()

    try:
        # Fetch vulnerability data
        data = get_vulnerabilities(args.version, args.timeout)

        if data is None:
            print('\n[!] Failed to fetch vulnerability data')
            return 1

        # Output mode
        if args.json:
            # Raw JSON output
            print(json.dumps(data, indent=2))
        else:
            # Formatted output
            vuln_count = display_vulnerabilities(data, args.verbose)

            print('\n' + '=' * 70)
            print(f'Total vulnerabilities found: {vuln_count}')
            print('=' * 70)

        return 0

    except KeyboardInterrupt:
        print('\n[!] Operation cancelled by user')
        return 1
    except Exception as e:
        print(f'\n[!] Fatal error: {e}')
        return 1


if __name__ == '__main__':
    sys.exit(main())
