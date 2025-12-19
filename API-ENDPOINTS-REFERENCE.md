# API Endpoints Reference - For Your Use Case

## HeyReach API Endpoints You Need

**Base URL:** `https://api.heyreach.io`
**Authentication:** Add header `X-API-KEY: your_api_key`
**Rate Limit:** 300 requests/minute

### 1. Check API Key (Testing)
```
POST /api/public/auth/CheckApiKey
```
**Purpose:** Verify your API key works
**When to use:** During setup, before going live

---

### 2. Get All LinkedIn Accounts
```
POST /api/public/li_account/GetAll
```
**Purpose:** Get list of your connected LinkedIn accounts
**When to use:** Setup, to verify accounts are connected
**Response:** List of LinkedIn accounts you can send from

---

### 3. Add Leads to List/Campaign ⭐ (CRITICAL)
```
POST /api/public/list/AddLeadsToListV2
```
**Purpose:** Add contacts to your LinkedIn outreach campaign
**When to use:** Every time you want to start LinkedIn outreach for new contacts

**Request Body:**
```json
{
  "list_id": "your_list_id",
  "leads": [
    {
      "name": "John Doe",
      "linkedin_url": "https://linkedin.com/in/johndoe",
      "company": "Acme Inc"
    }
  ]
}
```

**What happens after:**
- HeyReach automatically sends connection request
- HeyReach sends follow-up message (based on your campaign sequence)

---

### 4. Get Campaign Data (For Reply Detection)
```
POST /api/public/campaigns/GetAll
```
**Purpose:** Get all campaigns with lead data
**When to use:** Every 15 minutes to check for replies

**Response includes:**
- Campaign details
- Lead status for each contact
- Whether they replied
- Message history

**Note:** You'll need to parse this response to detect replies

---

### 5. Pause/Stop Lead (When Reply Detected on Email)
```
POST /api/public/campaigns/pause-lead
```
**Purpose:** Stop LinkedIn outreach for a specific contact
**When to use:** When someone replies via email, pause their LinkedIn campaign

**Request Body:**
```json
{
  "lead_id": "lead_id_from_heyreach"
}
```

---

## Instantly API Endpoints You Need

**Base URL:** `https://api.instantly.ai`
**Authentication:** Add header `Authorization: Bearer your_api_key`

### 1. Get Current Workspace (Testing)
```
GET /api/v2/workspaces/current
```
**Purpose:** Verify your API key works
**When to use:** During setup

---

### 2. Get All Campaigns
```
GET /api/v2/campaigns
```
**Purpose:** List your email campaigns to get Campaign ID
**When to use:** Setup, to find the campaign ID you'll use

---

### 3. Add Lead to Campaign ⭐ (CRITICAL)
```
POST /api/v2/leads
```
**Purpose:** Add contact to email campaign
**When to use:** When LinkedIn outreach times out (after 7 days no response)

**Request Body:**
```json
{
  "campaign_id": "your_campaign_id",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "company_name": "Acme Inc",
  "variables": {
    "custom_field_1": "Software Engineer",
    "custom_field_2": "SaaS"
  }
}
```

**What happens after:**
- Instantly sends intro email immediately (or based on campaign settings)
- Instantly sends follow-up email after 4-5 days (based on sequence)

---

### 4. List Leads (For Reply Detection)
```
POST /api/v2/leads/list
```
**Purpose:** Get all leads in a campaign with their status
**When to use:** Every 15 minutes to check for email replies

**Request Body:**
```json
{
  "campaign_id": "your_campaign_id"
}
```

**Response includes:**
- Lead email
- Reply status
- Reply count
- Email status

---

### 5. Delete Lead (When Reply Detected on LinkedIn) ⭐
```
DELETE /api/v2/leads/{lead_id}
```
**Purpose:** Remove contact from email campaign
**When to use:** When someone replies on LinkedIn, remove them from Instantly

**URL:** `/api/v2/leads/lead_abc123`

---

### 6. Get Lead by ID (Optional)
```
GET /api/v2/leads/{lead_id}
```
**Purpose:** Get detailed info about a specific lead
**When to use:** Troubleshooting, checking individual lead status

---

## Workflow Summary

### When Contact is Added to System (NEW state)

**HeyReach Endpoint Used:**
```
POST /api/public/list/AddLeadsToListV2
```
- Adds contact to LinkedIn campaign
- HeyReach sends connection request automatically
- Contact state → LINKEDIN_SENT

---

### Every 15 Minutes (Reply Detection)

**Check HeyReach:**
```
POST /api/public/campaigns/GetAll
```
- Get all campaign data
- Parse response for replies
- If reply found → Update state to REPLIED

**Check Instantly:**
```
POST /api/v2/leads/list
```
- Get all leads in campaign
- Check for replies
- If reply found → Update state to REPLIED

**If Reply on LinkedIn:**
```
DELETE /api/v2/leads/{lead_id}
```
- Remove from Instantly email campaign

**If Reply on Email:**
```
POST /api/public/campaigns/pause-lead
```
- Pause LinkedIn outreach

---

### After 7 Days (LinkedIn Timeout)

**Instantly Endpoint Used:**
```
POST /api/v2/leads
```
- Add contact to email campaign
- Instantly sends intro email
- Contact state → EMAIL_SENT

---

## Quick Reference Table

| Action | Platform | Endpoint | Method |
|--------|----------|----------|--------|
| Add to LinkedIn campaign | HeyReach | `/api/public/list/AddLeadsToListV2` | POST |
| Check LinkedIn replies | HeyReach | `/api/public/campaigns/GetAll` | POST |
| Stop LinkedIn outreach | HeyReach | `/api/public/campaigns/pause-lead` | POST |
| Add to email campaign | Instantly | `/api/v2/leads` | POST |
| Check email replies | Instantly | `/api/v2/leads/list` | POST |
| Stop email outreach | Instantly | `/api/v2/leads/{lead_id}` | DELETE |

---

## Testing Sequence

### 1. Test HeyReach Connection
```bash
curl -X POST https://api.heyreach.io/api/public/auth/CheckApiKey \
  -H "X-API-KEY: your_key"
```

### 2. Test Instantly Connection
```bash
curl https://api.instantly.ai/api/v2/workspaces/current \
  -H "Authorization: Bearer your_key"
```

### 3. Get HeyReach List ID
```bash
curl -X POST https://api.heyreach.io/api/public/campaigns/GetAll \
  -H "X-API-KEY: your_key"
```

### 4. Get Instantly Campaign ID
```bash
curl https://api.instantly.ai/api/v2/campaigns \
  -H "Authorization: Bearer your_key"
```

### 5. Add Test Contact to HeyReach
```bash
curl -X POST https://api.heyreach.io/api/public/list/AddLeadsToListV2 \
  -H "X-API-KEY: your_key" \
  -H "Content-Type: application/json" \
  -d '{
    "list_id": "your_list_id",
    "leads": [{
      "name": "Test User",
      "linkedin_url": "https://linkedin.com/in/testuser",
      "company": "Test Co"
    }]
  }'
```

### 6. Add Test Contact to Instantly
```bash
curl -X POST https://api.instantly.ai/api/v2/leads \
  -H "Authorization: Bearer your_key" \
  -H "Content-Type: application/json" \
  -d '{
    "campaign_id": "your_campaign_id",
    "email": "test@example.com",
    "first_name": "Test",
    "last_name": "User",
    "company_name": "Test Co"
  }'
```

---

## Important Notes

### HeyReach

1. **List ID vs Campaign ID:**
   - You add leads to a "list"
   - The list is part of a campaign
   - Get List ID from your campaign settings

2. **Reply Detection:**
   - HeyReach doesn't have a dedicated "get replies" endpoint
   - You need to parse the GetAll response
   - Look for leads with `status: "replied"` or `has_reply: true`

3. **Rate Limits:**
   - 300 requests/minute is generous
   - Hourly processing shouldn't hit limits
   - Batch your requests when possible

### Instantly

1. **Campaign Setup Required:**
   - Create campaign in Instantly UI first
   - Set up email sequence (intro + follow-up)
   - Then use API to add leads to it

2. **Lead IDs:**
   - Save the lead_id returned when adding contacts
   - You need this ID to remove them later

3. **Reply Detection:**
   - Check `replied: true` or `reply_count > 0` in lead data
   - Instantly tracks replies automatically

---

## What You DON'T Need

You DON'T need these endpoints for your use case:

**HeyReach:**
- ❌ Manual message sending endpoints (campaign handles this)
- ❌ Individual lead update endpoints (use campaigns)
- ❌ Analytics endpoints (nice to have, but not critical)

**Instantly:**
- ❌ Account management endpoints
- ❌ Email warmup endpoints (handle in UI)
- ❌ Supersearch enrichment (unless you want lead enrichment)
- ❌ Workspace group management

Keep it simple - use only the endpoints listed above!

---

## Next Steps

1. ✅ Save your API keys
2. ✅ Test connections with curl commands above
3. ✅ Create campaigns in HeyReach and Instantly UI
4. ✅ Get your List ID and Campaign ID
5. ✅ Use the n8n workflows (they call these endpoints for you)
6. ✅ Test with 2-3 contacts
7. ✅ Monitor for replies
8. ✅ Scale up!
