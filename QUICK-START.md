# Quick Start Guide

**Get your multi-channel outreach system running in 30 minutes**

---

## Step 1: Get API Keys (5 min)

### HeyReach
1. Login → Settings → API → Generate Key
2. Copy and save: `HEYREACH_API_KEY`

### Instantly
1. Login → Settings → API Keys → Create New
2. Copy and save: `INSTANTLY_API_KEY`

---

## Step 2: Test APIs (2 min)

```bash
python scripts/test_api_connections.py
```

Enter your API keys when prompted. Should see: ✓ ALL API CONNECTIONS SUCCESSFUL!

---

## Step 3: Create Campaigns (10 min)

### HeyReach Campaign
1. New Campaign → "LinkedIn Outreach"
2. Add sequence:
   - **Step 1:** Connection request (use template from `templates/linkedin-messages.md`)
   - **Step 2:** Follow-up after 2 days
3. Get **List ID** from campaign settings → Save it

### Instantly Campaign
1. New Campaign → "Email Outreach"
2. Add sequence:
   - **Email 1:** Intro (Day 0) - use template from `templates/email-templates.md`
   - **Email 2:** Follow-up (Day 4)
3. Get **Campaign ID** from URL → Save it

---

## Step 4: Set Up Google Sheets (3 min)

1. Create new sheet: "Outreach Contacts"
2. Copy header row from system design doc
3. Get **Sheet ID** from URL
4. Share with your n8n Google account

---

## Step 5: Configure n8n (5 min)

1. **Import Workflows:**
   - Import all 4 JSON files from `n8n-workflows/` folder

2. **Set Environment Variables:**
   ```
   HEYREACH_API_KEY=your_key
   INSTANTLY_API_KEY=your_key
   HEYREACH_LIST_ID=your_list_id
   INSTANTLY_CAMPAIGN_ID=your_campaign_id
   GOOGLE_SHEET_ID=your_sheet_id
   LINKEDIN_TO_EMAIL_DAYS=7
   ```

3. **Activate Workflows:**
   - Workflow 2, 3, 4 → Activate
   - Workflow 1 → Leave inactive (manual)

---

## Step 6: Test (5 min)

1. **Prepare test CSV:**
   ```csv
   name,email,linkedin_url,company
   Your Name,your@email.com,https://linkedin.com/in/yourprofile,Test Co
   ```

2. **Validate:**
   ```bash
   python scripts/validate_contacts.py test.csv
   ```

3. **Import in n8n:**
   - Open Workflow 1
   - Execute manually
   - Upload test.csv

4. **Verify:**
   - Check Google Sheets (contact added)
   - Wait 5 min → Check HeyReach (connection request sent)
   - Check workflow execution logs

---

## Step 7: Monitor & Scale

**First 24 hours:**
- Monitor workflow executions
- Check for errors
- Verify reply detection works

**After successful test:**
- Upload 50-100 contacts
- Monitor for a week
- Scale to full list

---

## Key Files Reference

| File | Purpose |
|------|---------|
| [SETUP-GUIDE.md](SETUP-GUIDE.md) | Complete setup instructions |
| [API-ENDPOINTS-REFERENCE.md](API-ENDPOINTS-REFERENCE.md) | API endpoints you need |
| [README.md](README.md) | Full documentation |
| `templates/linkedin-messages.md` | LinkedIn message templates |
| `templates/email-templates.md` | Email templates |
| `templates/contacts-template.csv` | CSV format example |

---

## Need Help?

1. **Workflows not running?** → Check environment variables
2. **API errors?** → Run `python scripts/test_api_connections.py`
3. **CSV errors?** → Run `python scripts/validate_contacts.py your.csv`
4. **Other issues?** → See [SETUP-GUIDE.md](SETUP-GUIDE.md#troubleshooting-guide)

---

## What's Automated

✅ LinkedIn connection requests (HeyReach)
✅ LinkedIn follow-ups (HeyReach)
✅ Email intro (Instantly)
✅ Email follow-ups (Instantly)
✅ Reply detection (both platforms)
✅ Cross-platform sync (stop spam)

## What You Do

👉 Create campaigns (one-time setup)
👉 Upload contact CSV
👉 Monitor daily (5-10 min)
👉 Respond to replies

---

**That's it! You're ready to go. 🚀**
