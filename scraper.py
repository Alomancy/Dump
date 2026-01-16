#!/usr/bin/env python3
"""
Web Scraper - Extract emails and phone numbers from webpages
Migrated to Python 3 with enhanced error handling and functionality
"""

import urllib.request
import urllib.error
import re
import sys
import argparse


def wget(url, timeout=10):
    """
    Try to retrieve a webpage via its URL and return its contents

    Args:
        url (str): The URL to fetch
        timeout (int): Request timeout in seconds

    Returns:
        str: The webpage content

    Raises:
        urllib.error.URLError: If the URL cannot be reached
        urllib.error.HTTPError: If the server returns an error
    """
    print('[*] Fetching URL...')

    try:
        # Add user-agent to avoid being blocked by some servers
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        request = urllib.request.Request(url, headers=headers)

        # Open URL with timeout
        with urllib.request.urlopen(request, timeout=timeout) as response:
            # Read and decode the content
            page = response.read().decode('utf-8', errors='ignore')
            print('[+] Successfully fetched webpage')
            return page

    except urllib.error.HTTPError as e:
        print(f'[!] HTTP Error {e.code}: {e.reason}')
        raise
    except urllib.error.URLError as e:
        print(f'[!] URL Error: {e.reason}')
        raise
    except Exception as e:
        print(f'[!] Unexpected error: {e}')
        raise


def find_emailAddr(web_page):
    """
    Find and print email addresses on a webpage

    Args:
        web_page (str): The webpage content to search

    Returns:
        list: List of found email addresses
    """
    print('\n[Type: Emails]')

    if not web_page:
        print('[!] No webpage content provided')
        return []

    try:
        # Enhanced regex to match email addresses
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', web_page)

        # Remove duplicates and sort
        emails = sorted(set(emails))

        print(f'[+] {len(emails)} Emails found:')
        for email in emails:
            print(f'    {email}')

        return emails

    except Exception as e:
        print(f'[!] Error searching for emails: {e}')
        return []


def find_phoneNum(web_page):
    """
    Find and print phone numbers on a webpage
    Supports multiple international formats

    Args:
        web_page (str): The webpage content to search

    Returns:
        list: List of found phone numbers
    """
    print("\n[Type: Phone Numbers]")

    if not web_page:
        print('[!] No webpage content provided')
        return []

    try:
        # Multiple regex patterns for different phone formats
        patterns = [
            r'\b07\d{9}\b',                              # UK mobile: 07123456789
            r'\b07\d{3}[.\s-]?\d{6}\b',                  # UK mobile: 07123 456789
            r'\+44\s?\d{4}[.\s-]?\d{6}\b',               # UK: +44 1234 567890
            r'\+44\s?\d{3}[.\s-]?\d{3}[.\s-]?\d{4}\b',   # UK: +44 123 456 7890
            r'\+?\d{1,3}[.\s-]?\(?\d{3}\)?[.\s-]?\d{3}[.\s-]?\d{4}\b',  # International
            r'\(\d{3}\)\s?\d{3}[.\s-]?\d{4}\b',          # US: (123) 456-7890
        ]

        phone_numbers = []
        for pattern in patterns:
            matches = re.findall(pattern, web_page, re.MULTILINE)
            phone_numbers.extend(matches)

        # Remove duplicates and sort
        phone_numbers = sorted(set(phone_numbers))

        print(f'[+] {len(phone_numbers)} Phone Numbers found:')
        for number in phone_numbers:
            print(f'    {number}')

        return phone_numbers

    except Exception as e:
        print(f'[!] Error searching for phone numbers: {e}')
        return []


def main():
    """Main function with argument parsing"""
    parser = argparse.ArgumentParser(
        description='Extract email addresses and phone numbers from webpages',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 scraper.py https://example.com
  python3 scraper.py https://fakenumber.org/generator/mobile --timeout 15
        """
    )

    parser.add_argument(
        'url',
        nargs='?',
        default='https://fakenumber.org/generator/mobile',
        help='URL to scrape (default: https://fakenumber.org/generator/mobile)'
    )

    parser.add_argument(
        '--timeout',
        type=int,
        default=10,
        help='Request timeout in seconds (default: 10)'
    )

    args = parser.parse_args()

    print('=' * 60)
    print('Web Scraper - Email and Phone Number Extractor')
    print('=' * 60)
    print(f'Target URL: {args.url}')
    print(f'Timeout: {args.timeout}s')
    print('=' * 60)

    try:
        # Fetch webpage
        web_page = wget(args.url, timeout=args.timeout)

        # Extract data
        emails = find_emailAddr(web_page)
        phone_numbers = find_phoneNum(web_page)

        # Summary
        print('\n' + '=' * 60)
        print('Summary:')
        print(f'  Total Emails: {len(emails)}')
        print(f'  Total Phone Numbers: {len(phone_numbers)}')
        print('=' * 60)

        return 0

    except KeyboardInterrupt:
        print('\n[!] Operation cancelled by user')
        return 1
    except Exception as e:
        print(f'\n[!] Fatal error: {e}')
        return 1


if __name__ == '__main__':
    sys.exit(main())
