#!/usr/bin/env python3
"""
API Connection Tester
Tests connections to HeyReach and Instantly APIs before setting up n8n workflows
"""

import os
import sys
import requests
from typing import Dict, Tuple


def test_heyreach_api(api_key: str) -> Tuple[bool, str]:
    """Test HeyReach API connection"""
    url = "https://api.heyreach.io/api/public/auth/CheckApiKey"
    headers = {
        "X-API-KEY": api_key,
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, headers=headers, timeout=10)

        if response.status_code == 200:
            return True, "✓ HeyReach API connection successful!"
        elif response.status_code == 401:
            return False, "✗ HeyReach API key is invalid (401 Unauthorized)"
        elif response.status_code == 403:
            return False, "✗ HeyReach API key doesn't have permission (403 Forbidden)"
        else:
            return False, f"✗ HeyReach API error: {response.status_code} - {response.text}"

    except requests.exceptions.Timeout:
        return False, "✗ HeyReach API request timed out"
    except requests.exceptions.ConnectionError:
        return False, "✗ Could not connect to HeyReach API (network error)"
    except Exception as e:
        return False, f"✗ HeyReach API error: {str(e)}"


def test_instantly_api(api_key: str) -> Tuple[bool, str]:
    """Test Instantly API connection"""
    url = "https://api.instantly.ai/api/v2/workspaces/current"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:
            workspace = response.json()
            workspace_name = workspace.get('name', 'Unknown')
            return True, f"✓ Instantly API connection successful! Workspace: {workspace_name}"
        elif response.status_code == 401:
            return False, "✗ Instantly API key is invalid (401 Unauthorized)"
        elif response.status_code == 403:
            return False, "✗ Instantly API key doesn't have permission (403 Forbidden)"
        else:
            return False, f"✗ Instantly API error: {response.status_code} - {response.text}"

    except requests.exceptions.Timeout:
        return False, "✗ Instantly API request timed out"
    except requests.exceptions.ConnectionError:
        return False, "✗ Could not connect to Instantly API (network error)"
    except Exception as e:
        return False, f"✗ Instantly API error: {str(e)}"


def get_heyreach_accounts(api_key: str) -> Tuple[bool, str]:
    """Get LinkedIn accounts from HeyReach"""
    url = "https://api.heyreach.io/api/public/li_account/GetAll"
    headers = {
        "X-API-KEY": api_key,
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, headers=headers, timeout=10)

        if response.status_code == 200:
            data = response.json()
            accounts = data.get('accounts', []) if isinstance(data, dict) else []
            count = len(accounts) if isinstance(accounts, list) else 0
            return True, f"✓ Found {count} LinkedIn account(s) in HeyReach"
        else:
            return False, f"✗ Could not fetch LinkedIn accounts: {response.status_code}"

    except Exception as e:
        return False, f"✗ Error fetching LinkedIn accounts: {str(e)}"


def get_instantly_campaigns(api_key: str) -> Tuple[bool, str]:
    """Get campaigns from Instantly"""
    url = "https://api.instantly.ai/api/v2/campaigns"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:
            campaigns = response.json()
            count = len(campaigns) if isinstance(campaigns, list) else 0
            return True, f"✓ Found {count} campaign(s) in Instantly"
        else:
            return False, f"✗ Could not fetch campaigns: {response.status_code}"

    except Exception as e:
        return False, f"✗ Error fetching campaigns: {str(e)}"


def main():
    print("=" * 80)
    print("API CONNECTION TESTER")
    print("=" * 80)
    print()

    # Get API keys from environment or prompt
    heyreach_key = os.getenv('HEYREACH_API_KEY')
    instantly_key = os.getenv('INSTANTLY_API_KEY')

    if not heyreach_key:
        print("Enter your HeyReach API key:")
        heyreach_key = input("> ").strip()

    if not instantly_key:
        print("Enter your Instantly API key:")
        instantly_key = input("> ").strip()

    print("\nTesting API connections...")
    print("-" * 80)

    all_passed = True

    # Test HeyReach
    print("\n1. Testing HeyReach API...")
    success, message = test_heyreach_api(heyreach_key)
    print(f"   {message}")
    if not success:
        all_passed = False
    else:
        # Get additional info
        success2, message2 = get_heyreach_accounts(heyreach_key)
        print(f"   {message2}")

    # Test Instantly
    print("\n2. Testing Instantly API...")
    success, message = test_instantly_api(instantly_key)
    print(f"   {message}")
    if not success:
        all_passed = False
    else:
        # Get additional info
        success2, message2 = get_instantly_campaigns(instantly_key)
        print(f"   {message2}")

    # Final result
    print()
    print("=" * 80)
    if all_passed:
        print("✓ ALL API CONNECTIONS SUCCESSFUL!")
        print("\nNext steps:")
        print("1. Copy these API keys to your n8n environment variables")
        print("2. Create campaigns in HeyReach and Instantly")
        print("3. Get the campaign/list IDs and add to n8n")
        print("4. Import the n8n workflow files")
        sys.exit(0)
    else:
        print("✗ SOME API CONNECTIONS FAILED")
        print("\nPlease fix the errors above before proceeding.")
        sys.exit(1)


if __name__ == "__main__":
    main()
