# Multi-Channel Outreach System Design

## Overview
Automated outreach system that starts with LinkedIn (HeyReach) and falls back to email (Instantly), with cross-platform reply detection to prevent spam.

## Contact States

```
NEW
  ↓
LINKEDIN_SENT (connection request sent)
  ↓
LINKEDIN_CONNECTED (connection accepted)
  ↓
LINKEDIN_FOLLOWUP_SENT (follow-up message sent)
  ↓
├─→ REPLIED (got reply on LinkedIn - STOP ALL)
└─→ LINKEDIN_NO_RESPONSE (after X days, move to email)
      ↓
    EMAIL_SENT (intro email sent)
      ↓
    EMAIL_FOLLOWUP_SENT (follow-up email sent)
      ↓
    ├─→ REPLIED (got reply on email - STOP ALL)
    └─→ NO_RESPONSE (campaign completed)
```

## System Architecture

### Components

1. **Contact Database** (Google Sheets or n8n database)
   - Stores all contacts with their current state
   - Tracks timestamps for each action
   - Central source of truth

2. **n8n Workflows**
   - Workflow 1: CSV Import & Contact Initialization
   - Workflow 2: LinkedIn Outreach Orchestrator
   - Workflow 3: Email Fallback Orchestrator
   - Workflow 4: Reply Detector & Cross-Platform Sync

3. **External APIs**
   - HeyReach API (LinkedIn automation)
   - Instantly API (Email automation)

## CSV Format Required

```csv
name,email,linkedin_url,company,custom_field_1,custom_field_2
John Doe,john@example.com,https://linkedin.com/in/johndoe,Acme Inc,Value1,Value2
```

**Minimum Required Columns:**
- `name` - Full name of contact
- `email` - Email address
- `linkedin_url` - LinkedIn profile URL

**Optional Columns:**
- `company` - Company name (for personalization)
- Any custom fields for message personalization

## Workflow Logic

### Workflow 1: CSV Import & Contact Initialization

**Trigger:** Manual upload or schedule
**Actions:**
1. Read CSV file
2. For each contact:
   - Create record in contact database
   - Set state = `NEW`
   - Set `created_at` timestamp
3. Trigger Workflow 2 (LinkedIn Outreach)

### Workflow 2: LinkedIn Outreach Orchestrator

**Trigger:** Schedule (runs every hour) or webhook from Workflow 1
**Actions:**
1. Query contacts where state = `NEW`
2. For each contact:
   - Add to HeyReach campaign
   - Send connection request with note
   - Update state = `LINKEDIN_SENT`
   - Set `linkedin_sent_at` timestamp

3. Query contacts where state = `LINKEDIN_CONNECTED` AND `linkedin_followup_sent_at` IS NULL
   - Check if connection accepted (query HeyReach API)
   - If connected AND waiting period passed:
     - Send follow-up message via HeyReach
     - Update state = `LINKEDIN_FOLLOWUP_SENT`
     - Set `linkedin_followup_sent_at` timestamp

4. Query contacts where state = `LINKEDIN_SENT` or `LINKEDIN_FOLLOWUP_SENT`
   - Check if X days passed since `linkedin_sent_at`
   - If no reply detected:
     - Update state = `LINKEDIN_NO_RESPONSE`
     - Trigger Workflow 3 (Email Fallback)

### Workflow 3: Email Fallback Orchestrator

**Trigger:** Schedule (runs every hour) or webhook from Workflow 2
**Actions:**
1. Query contacts where state = `LINKEDIN_NO_RESPONSE`
2. For each contact:
   - Add to Instantly campaign
   - Send intro email
   - Update state = `EMAIL_SENT`
   - Set `email_sent_at` timestamp

3. Query contacts where state = `EMAIL_SENT` AND follow-up period passed
   - Send follow-up email via Instantly
   - Update state = `EMAIL_FOLLOWUP_SENT`
   - Set `email_followup_sent_at` timestamp

### Workflow 4: Reply Detector & Cross-Platform Sync

**Trigger:** Schedule (runs every 15 minutes) or webhooks from HeyReach/Instantly
**Actions:**
1. **Check HeyReach for replies:**
   - Query HeyReach API for new messages
   - For each reply received:
     - Find contact in database
     - Update state = `REPLIED`
     - Set `replied_at` timestamp
     - Set `reply_source` = `linkedin`
     - **CRITICAL:** Remove from all Instantly campaigns
     - Pause any pending outreach

2. **Check Instantly for replies:**
   - Query Instantly API for new email replies
   - For each reply received:
     - Find contact in database
     - Update state = `REPLIED`
     - Set `replied_at` timestamp
     - Set `reply_source` = `email`
     - **CRITICAL:** Remove from all HeyReach campaigns
     - Pause any pending outreach

## Configuration Parameters

```javascript
{
  "linkedin_to_email_days": 7,           // Days to wait before moving to email
  "linkedin_followup_days": 2,           // Days after connection to send follow-up
  "email_followup_days": 3,              // Days between intro and follow-up email
  "reply_check_interval_minutes": 15,   // How often to check for replies
  "campaign_check_interval_minutes": 60  // How often to process campaigns
}
```

## Database Schema (Google Sheets or n8n DB)

| Column | Type | Description |
|--------|------|-------------|
| id | String | Unique identifier |
| name | String | Contact name |
| email | String | Email address |
| linkedin_url | String | LinkedIn profile URL |
| company | String | Company name |
| state | String | Current outreach state |
| created_at | DateTime | When contact was added |
| linkedin_sent_at | DateTime | When connection request sent |
| linkedin_connected_at | DateTime | When connection accepted |
| linkedin_followup_sent_at | DateTime | When LinkedIn follow-up sent |
| email_sent_at | DateTime | When intro email sent |
| email_followup_sent_at | DateTime | When email follow-up sent |
| replied_at | DateTime | When reply received |
| reply_source | String | 'linkedin' or 'email' |
| heyreach_campaign_id | String | HeyReach campaign ID |
| instantly_campaign_id | String | Instantly campaign ID |
| heyreach_lead_id | String | HeyReach lead ID |
| instantly_lead_id | String | Instantly lead ID |
| notes | String | Any additional notes |

## Error Handling

1. **API Rate Limits:**
   - Implement exponential backoff
   - Queue requests if rate limit hit

2. **Invalid Data:**
   - Skip contacts with missing required fields
   - Log errors for manual review

3. **Campaign Sync Failures:**
   - Retry up to 3 times
   - Flag contact for manual review if still failing

4. **Duplicate Detection:**
   - Check if email/LinkedIn URL already exists before adding
   - Skip duplicates with warning

## Setup Checklist

- [ ] HeyReach API key obtained
- [ ] Instantly API key obtained
- [ ] n8n instance running (cloud or self-hosted)
- [ ] Google Sheets created for contact database (or n8n database configured)
- [ ] CSV template created with required columns
- [ ] Message templates created for LinkedIn & Email
- [ ] Timing parameters configured
- [ ] All 4 workflows imported into n8n
- [ ] Test with 2-3 contacts first
- [ ] Monitor reply detection for 24 hours
- [ ] Scale to full contact list

## Next Steps

1. Import n8n workflow JSON files
2. Configure API credentials
3. Set up Google Sheets or database
4. Customize message templates
5. Test with small batch
6. Monitor and iterate
