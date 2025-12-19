# Multi-Channel Outreach System - Setup Guide

## Overview

This system automates LinkedIn and email outreach while preventing spam through intelligent cross-platform reply detection.

**Flow:**
1. Contact added to system
2. LinkedIn outreach via HeyReach (connection + follow-up)
3. If no LinkedIn response after 7 days → Email outreach via Instantly
4. If reply detected on either platform → Stop outreach on both platforms

---

## Prerequisites

### Required Accounts

1. **n8n** (workflow automation)
   - Cloud: https://n8n.io/cloud (easiest)
   - Self-hosted: https://docs.n8n.io/hosting/

2. **HeyReach** (LinkedIn automation)
   - Sign up: https://www.heyreach.io/
   - Get API key: Settings → API → Generate Key

3. **Instantly** (Email automation)
   - Sign up: https://instantly.ai/
   - Get API key: Settings → API Keys → Create New Key

4. **Google Sheets** (contact database)
   - Create a new Google Sheet
   - Name it "Outreach Contacts"
   - Share with your n8n Google account

### Required Tools

- Python 3.8+ (for validation scripts)
- CSV file with your contacts

---

## Step 1: Prepare Your Contact List

### 1.1 Create Your CSV

Use the template at `templates/contacts-template.csv`:

```csv
name,email,linkedin_url,company,custom_field_1,custom_field_2
John Doe,john@example.com,https://linkedin.com/in/johndoe,Acme Inc,Software Engineer,
```

**Required columns:**
- `name` - Full name
- `email` - Email address
- `linkedin_url` - Full LinkedIn profile URL

**Optional columns:**
- `company` - Company name (recommended for personalization)
- `custom_field_1`, `custom_field_2` - Any additional data for personalization

### 1.2 Validate Your CSV

Run the validation script:

```bash
python scripts/validate_contacts.py your-contacts.csv
```

This will check for:
- Missing required fields
- Invalid email formats
- Invalid LinkedIn URLs
- Duplicate contacts

Fix any errors before proceeding.

---

## Step 2: Set Up API Keys

### 2.1 Get Your API Keys

**HeyReach:**
1. Log in to HeyReach
2. Go to Settings → Integrations → API
3. Click "Generate API Key"
4. Copy and save it securely

**Instantly:**
1. Log in to Instantly
2. Go to Settings → API & Webhooks → API Keys
3. Click "Create API Key"
4. Give it a name (e.g., "n8n Integration")
5. Copy and save it securely

### 2.2 Test Your API Keys

Run the test script:

```bash
# Option 1: Set environment variables first
export HEYREACH_API_KEY="your_heyreach_key"
export INSTANTLY_API_KEY="your_instantly_key"
python scripts/test_api_connections.py

# Option 2: Script will prompt for keys
python scripts/test_api_connections.py
```

This will verify:
- API keys are valid
- You have access to both platforms
- LinkedIn accounts are connected (HeyReach)
- Campaigns exist (or can be created)

---

## Step 3: Create Campaigns

### 3.1 HeyReach Campaign Setup

1. **Create Campaign:**
   - Log in to HeyReach
   - Click "New Campaign"
   - Name it: "LinkedIn Outreach - [Your Campaign Name]"

2. **Add Sequence Steps:**

   **Step 1: Connection Request**
   - Type: Connection Request
   - Message: Use template from `templates/linkedin-messages.md`
   - Variables: Use `{{name}}`, `{{company}}` for personalization

   **Step 2: Follow-up Message**
   - Type: Message
   - Delay: 2-3 days after connection accepted
   - Message: Use follow-up template from `templates/linkedin-messages.md`

3. **Campaign Settings:**
   - Daily limit: Start with 20-30 connections/day (LinkedIn limit)
   - Timezone: Your target audience's timezone
   - Active hours: 9am - 5pm (their time)
   - Skip weekends: Yes

4. **Get Campaign/List ID:**
   - You'll need the List ID to add contacts via API
   - Find it in the URL or campaign settings
   - Save it as: `HEYREACH_LIST_ID`

### 3.2 Instantly Campaign Setup

1. **Create Campaign:**
   - Log in to Instantly
   - Click "New Campaign"
   - Name it: "Email Outreach - [Your Campaign Name]"

2. **Add Email Sequence:**

   **Email 1: Intro Email (Day 0)**
   - Subject: Use template from `templates/email-templates.md`
   - Body: Use intro email template
   - Variables: Map `{{firstName}}`, `{{lastName}}`, `{{company}}`

   **Email 2: Follow-up Email (Day 4-5)**
   - Subject: `Re: [Original Subject]`
   - Body: Use follow-up email template
   - Delay: 4-5 days

3. **Campaign Settings:**
   - Daily send limit: 50-100 per email account
   - Timezone: Recipient timezone
   - Sending window: 8am - 5pm
   - Track opens: Yes
   - Track clicks: Yes
   - Skip weekends: Yes

4. **Email Warmup:**
   - Enable warmup for your sending accounts
   - Wait 7-14 days before sending cold emails
   - Gradually increase daily limits

5. **Get Campaign ID:**
   - Copy from URL: `https://app.instantly.ai/app/campaigns/{CAMPAIGN_ID}`
   - Save it as: `INSTANTLY_CAMPAIGN_ID`

---

## Step 4: Set Up Google Sheets

### 4.1 Create Database Sheet

1. Create a new Google Sheet named "Outreach Contacts"
2. Add these column headers in row 1:

```
id | name | email | linkedin_url | company | state | created_at | linkedin_sent_at | linkedin_connected_at | linkedin_followup_sent_at | email_sent_at | email_followup_sent_at | replied_at | reply_source | heyreach_campaign_id | instantly_campaign_id | heyreach_lead_id | instantly_lead_id | notes
```

3. Get the Sheet ID:
   - From URL: `https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit`
   - Save it as: `GOOGLE_SHEET_ID`

### 4.2 Connect to n8n

1. In n8n, go to Credentials
2. Add "Google Sheets OAuth2" credential
3. Follow the OAuth flow to authorize
4. Test the connection

---

## Step 5: Configure n8n Environment Variables

### 5.1 Add Environment Variables

In n8n, go to Settings → Environment Variables and add:

```env
# API Keys
HEYREACH_API_KEY=your_heyreach_api_key_here
INSTANTLY_API_KEY=your_instantly_api_key_here

# Campaign/List IDs
HEYREACH_LIST_ID=your_heyreach_list_id_here
INSTANTLY_CAMPAIGN_ID=your_instantly_campaign_id_here

# Google Sheets
GOOGLE_SHEET_ID=your_google_sheet_id_here

# Timing Configuration (in days)
LINKEDIN_TO_EMAIL_DAYS=7
LINKEDIN_FOLLOWUP_DAYS=2
EMAIL_FOLLOWUP_DAYS=4

# n8n Webhook Base URL (for triggering workflows)
N8N_WEBHOOK_BASE_URL=https://your-n8n-instance.com
```

**Note:** If self-hosting n8n, set these in your `.env` file or docker-compose.

---

## Step 6: Import n8n Workflows

### 6.1 Import Workflow Files

1. In n8n, click "+" → "Import from File"
2. Import each workflow in order:
   - `n8n-workflows/1-csv-import-workflow.json`
   - `n8n-workflows/2-linkedin-outreach-workflow.json`
   - `n8n-workflows/3-email-outreach-workflow.json`
   - `n8n-workflows/4-reply-detection-sync-workflow.json`

### 6.2 Activate Workflows

1. **Workflow 1 (CSV Import):** Leave inactive (manual trigger)
2. **Workflow 2 (LinkedIn Outreach):** Activate (runs hourly)
3. **Workflow 3 (Email Outreach):** Activate (runs hourly)
4. **Workflow 4 (Reply Detection):** Activate (runs every 15 min)

### 6.3 Configure Webhook URLs

If using webhooks between workflows:
1. Get webhook URLs from workflow settings
2. Update triggering nodes with correct URLs

---

## Step 7: Test with Small Batch

### 7.1 Prepare Test Contacts

1. Create a small CSV with 2-3 test contacts
2. Use your own email/LinkedIn or colleagues who know it's a test
3. Validate the CSV

### 7.2 Run Import Workflow

1. Open "Workflow 1: CSV Import"
2. Click "Execute Workflow"
3. Upload your test CSV
4. Check execution results
5. Verify contacts appear in Google Sheet

### 7.3 Monitor Workflows

Watch the automated workflows over the next hour:

**After 5-10 minutes:**
- Check Workflow 2 execution
- Verify contacts added to HeyReach
- Check Google Sheet - state should be "LINKEDIN_SENT"

**After 7 days (or adjust LINKEDIN_TO_EMAIL_DAYS to 1 for testing):**
- Verify Workflow 3 triggers
- Check contacts added to Instantly campaign
- Verify state changes to "EMAIL_SENT"

**Reply Testing:**
- Send a test reply on LinkedIn
- Wait up to 15 minutes
- Check Workflow 4 execution
- Verify state changes to "REPLIED"
- Confirm contact removed from other platform

### 7.4 Troubleshooting

If something doesn't work:

1. **Check Workflow Execution Logs:**
   - Click on failed workflow
   - Review error messages
   - Common issues: API rate limits, invalid credentials, wrong IDs

2. **Verify API Keys:**
   - Re-run `scripts/test_api_connections.py`

3. **Check Environment Variables:**
   - Make sure all variables are set correctly
   - No extra spaces or quotes

4. **Google Sheets Permissions:**
   - Ensure n8n has edit access
   - Check sheet name matches

---

## Step 8: Scale to Full List

### 8.1 Pre-Launch Checklist

- [ ] Test batch successful (2-3 contacts)
- [ ] LinkedIn outreach working
- [ ] Email outreach working
- [ ] Reply detection working
- [ ] Cross-platform sync working
- [ ] No API errors in last 24 hours
- [ ] Message templates reviewed and approved
- [ ] Compliance checked (GDPR, CAN-SPAM, etc.)

### 8.2 Gradual Rollout

**Week 1:** Upload 50-100 contacts
- Monitor daily
- Check acceptance/response rates
- Adjust messaging if needed

**Week 2:** Upload 200-300 contacts
- Continue monitoring
- Optimize based on Week 1 results

**Week 3+:** Full list
- Batch upload in groups of 500
- Maintain monitoring routine

### 8.3 Monitoring Metrics

Track these KPIs daily:

**LinkedIn (HeyReach):**
- Connection acceptance rate (target: >40%)
- Response rate (target: >10%)
- Accounts flagged/restricted (keep at 0)

**Email (Instantly):**
- Deliverability rate (target: >95%)
- Open rate (target: >40%)
- Reply rate (target: >5%)
- Spam complaints (keep at <0.1%)

**Overall:**
- Reply detection accuracy
- Cross-platform sync success rate
- Total conversations started

---

## Step 9: Maintenance & Optimization

### 9.1 Daily Tasks

- Check workflow execution logs (5 min)
- Review new replies (10-15 min)
- Monitor metrics dashboard (5 min)

### 9.2 Weekly Tasks

- Analyze performance metrics
- A/B test message variations
- Update contact database
- Clean up completed contacts

### 9.3 Monthly Tasks

- Review and update message templates
- Analyze conversion rates
- Optimize timing parameters
- Scale or adjust daily limits

---

## Troubleshooting Guide

### Common Issues

**1. Contacts Not Added to HeyReach**
- Check API key permissions
- Verify List ID is correct
- Check LinkedIn account limits
- Review HeyReach account status

**2. Emails Not Sending**
- Check Instantly campaign is active
- Verify email accounts are warmed up
- Check daily send limits not exceeded
- Review sending window settings

**3. Replies Not Detected**
- Check Workflow 4 execution logs
- Verify API response structure (may need adjustment)
- Check Google Sheet permissions
- Increase polling frequency if needed

**4. Cross-Platform Sync Failing**
- Review error logs in Workflow 4
- Check API rate limits
- Verify lead IDs are being saved correctly
- Test API endpoints manually

**5. Workflow Not Triggering**
- Check if workflow is activated
- Verify cron expression is correct
- Check n8n instance timezone settings
- Review webhook URLs if using webhooks

---

## Best Practices

### Compliance

✅ **Do:**
- Get consent where required (GDPR)
- Include unsubscribe links (Instantly does this automatically)
- Respect opt-outs immediately
- Keep accurate records
- Honor do-not-contact lists

❌ **Don't:**
- Send to purchased lists
- Ignore opt-out requests
- Use deceptive subject lines
- Send from personal accounts without permission

### Deliverability

✅ **Do:**
- Warm up email accounts (7-14 days)
- Start with low daily limits
- Use personalization
- Maintain clean sender reputation
- Monitor spam complaints

❌ **Don't:**
- Send high volume immediately
- Use spam trigger words
- Send attachments in cold emails
- Ignore bounce rates
- Use free email providers for bulk sending

### LinkedIn Safety

✅ **Do:**
- Stay under 20-30 connections/day per account
- Use natural language
- Personalize connection requests
- Accept connections from others
- Engage with content regularly

❌ **Don't:**
- Send generic copy-paste messages
- Connect with everyone in sight
- Use automation tools that violate LinkedIn ToS
- Send connection requests outside business hours
- Withdraw connection requests

---

## Support & Resources

### Documentation

- HeyReach API: https://documenter.getpostman.com/view/23808049/2sA2xb5F75
- Instantly API: https://developer.instantly.ai/
- n8n Documentation: https://docs.n8n.io/

### Getting Help

1. Check workflow execution logs
2. Review this setup guide
3. Run validation scripts
4. Check API status pages
5. Contact platform support if API issues persist

---

## FAQ

**Q: How many contacts can I outreach per day?**
A: Start with 20-30 LinkedIn connections and 50-100 emails per day. Scale gradually.

**Q: What if someone replies to both LinkedIn and email?**
A: The system detects the first reply and marks them as REPLIED, stopping further outreach.

**Q: Can I customize the timing?**
A: Yes! Adjust the environment variables for timing (days between steps).

**Q: What happens if an API goes down?**
A: n8n will log errors. Workflows will retry on the next scheduled run. Monitor logs daily.

**Q: Can I add more sequence steps?**
A: Yes, but do it in HeyReach/Instantly directly. The n8n workflows just add contacts to campaigns.

**Q: How do I export replied contacts?**
A: Filter Google Sheet by `state = REPLIED` and export to CSV.

**Q: Can I use this for multiple campaigns?**
A: Yes, duplicate the workflows and use different campaign IDs for each.

**Q: Is this compliant with GDPR/CAN-SPAM?**
A: The tools support compliance, but YOU are responsible for following laws. Consult legal counsel.

---

## Success Checklist

Before going live, ensure:

- [ ] All API keys tested and working
- [ ] Campaigns created in HeyReach and Instantly
- [ ] Message templates reviewed and approved
- [ ] All 4 n8n workflows imported and activated
- [ ] Environment variables configured correctly
- [ ] Google Sheet set up with proper permissions
- [ ] Test batch completed successfully (2-3 contacts)
- [ ] Reply detection confirmed working
- [ ] Cross-platform sync confirmed working
- [ ] Compliance requirements reviewed
- [ ] Monitoring dashboard set up
- [ ] Team trained on daily operations

---

## What's Next?

You're all set! 🎉

1. Start with a small batch (50-100 contacts)
2. Monitor closely for the first week
3. Optimize based on results
4. Scale gradually
5. Keep improving your messaging

**Good luck with your outreach! 🚀**
