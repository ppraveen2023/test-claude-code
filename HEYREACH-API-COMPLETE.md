# Complete HeyReach API Endpoints Reference

**Base URL:** `https://api.heyreach.io`
**Authentication:** Header `X-API-KEY: your_api_key`
**Rate Limit:** 300 requests per minute

---

## 1. Authentication Endpoints

### Check API Key
```
POST /api/public/auth/CheckApiKey
```
**What it does:** Validates your API key to ensure it's active and has proper permissions

**Request Headers:**
- `X-API-KEY`: your_api_key

**Response:**
```json
{
  "success": true
}
```

**When to use:**
- Initial setup to verify API key works
- Health checks in your application
- Troubleshooting authentication issues

---

## 2. LinkedIn Account Endpoints

### Get All LinkedIn Accounts
```
POST /api/public/li_account/GetAll
```
**What it does:** Returns all LinkedIn accounts connected to your HeyReach workspace

**Request Headers:**
- `X-API-KEY`: your_api_key
- `Content-Type`: application/json

**Optional Parameters:**
- `offset`: Pagination offset (default: 0)
- `limit`: Number of results (default: 20)
- `keyword`: Search filter for account names

**Response:**
```json
{
  "accounts": [
    {
      "id": "account_123",
      "name": "John Doe",
      "linkedin_url": "https://linkedin.com/in/johndoe",
      "email": "john@company.com",
      "status": "active",
      "connection_limit": 100,
      "daily_connections_sent": 25
    }
  ],
  "total": 5,
  "offset": 0,
  "limit": 20
}
```

**When to use:**
- Check which LinkedIn accounts are available for sending
- Monitor account status and daily limits
- Verify accounts before starting campaigns

---

### Get Sender Network Profiles
```
GET /api/public/senders/{id}/network
```
**What it does:** Retrieves the network/connections of a specific LinkedIn sender account

**Path Parameters:**
- `id`: LinkedIn account ID

**When to use:**
- Analyze sender's network before targeting
- Verify connection overlap

---

## 3. Campaign Endpoints

### Get All Campaigns
```
POST /api/public/campaigns/GetAll
```
**What it does:** Returns all campaigns in your workspace with leads, stats, and current status

**Request Headers:**
- `X-API-KEY`: your_api_key
- `Content-Type`: application/json

**Optional Parameters:**
- `offset`: Pagination offset
- `limit`: Number of campaigns to return
- `status`: Filter by status (ACTIVE, PAUSED, COMPLETED)

**Response:**
```json
{
  "campaigns": [
    {
      "id": "campaign_123",
      "name": "Q1 Outreach Campaign",
      "list_id": "list_456",
      "status": "ACTIVE",
      "created_at": "2025-01-15T10:00:00Z",
      "total_leads": 150,
      "leads": [
        {
          "id": "lead_789",
          "name": "Jane Smith",
          "linkedin_url": "https://linkedin.com/in/janesmith",
          "status": "connected",
          "has_reply": false,
          "connection_sent_at": "2025-01-16T09:00:00Z",
          "messages_sent": 1,
          "messages_received": 0
        }
      ],
      "stats": {
        "connection_requests_sent": 100,
        "connections_accepted": 45,
        "messages_sent": 45,
        "replies_received": 12
      }
    }
  ],
  "total": 10
}
```

**When to use:**
- Monitor campaign performance
- Get campaign and list IDs for other operations
- Check for new replies from leads
- Analyze campaign statistics

---

### Get Active Campaigns
```
GET /api/public/campaigns/active
```
**What it does:** Returns only campaigns with ACTIVE status that have LinkedIn senders connected and ready to accept leads

**When to use:**
- Find campaigns ready for adding new leads
- Validate campaign before bulk import

---

### Get Campaign by ID
```
GET /api/public/campaigns/{id}
```
**What it does:** Retrieves detailed information about a specific campaign

**Path Parameters:**
- `id`: Campaign ID

**Response:** Detailed campaign object with full lead list and statistics

**When to use:**
- Deep dive into specific campaign performance
- Retrieve full lead history for a campaign

---

### Pause/Resume Campaign
```
PATCH /api/public/campaigns/{id}/status
```
**What it does:** Pauses or resumes a campaign

**Path Parameters:**
- `id`: Campaign ID

**Request Body:**
```json
{
  "status": "PAUSED"
}
```
or
```json
{
  "status": "ACTIVE"
}
```

**When to use:**
- Temporarily stop outreach (e.g., holidays, strategy changes)
- Resume paused campaigns
- Emergency stop for problematic campaigns

---

### Pause Specific Lead
```
POST /api/public/campaigns/pause-lead
```
**What it does:** Pauses outreach for a specific lead in a campaign (stops sending more messages, but doesn't remove them)

**Request Body:**
```json
{
  "lead_id": "lead_789"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Lead paused successfully"
}
```

**When to use:**
- Stop outreach when lead replies on another channel
- Pause problematic leads
- Manually stop specific contacts

---

## 4. List & Lead Management Endpoints

### Get All Lists
```
GET /api/public/lists
```
**What it does:** Retrieves all lead lists in your workspace

**Optional Parameters:**
- `offset`: Pagination offset
- `limit`: Number of results

**Response:**
```json
{
  "lists": [
    {
      "id": "list_456",
      "name": "Software Engineers - SaaS",
      "type": "lead",
      "created_at": "2025-01-10T00:00:00Z",
      "total_leads": 250,
      "campaign_id": "campaign_123"
    }
  ]
}
```

**When to use:**
- Find list IDs for adding leads
- Organize and manage lead lists
- Audit your lead database

---

### Create New List
```
POST /api/public/lists
```
**What it does:** Creates a new lead or company list

**Request Body:**
```json
{
  "name": "New Lead List - Q1 2025",
  "type": "lead"
}
```

**Response:**
```json
{
  "id": "list_789",
  "name": "New Lead List - Q1 2025",
  "type": "lead"
}
```

**When to use:**
- Organize leads by segment
- Create lists for different campaigns
- Separate lead types (prospects, customers, partners)

---

### Add Leads to List V2 ⭐ (Most Important)
```
POST /api/public/list/AddLeadsToListV2
```
**What it does:** Adds one or more leads to a list/campaign. HeyReach will then automatically execute your campaign sequence (connection request, messages, etc.)

**Request Body:**
```json
{
  "list_id": "list_456",
  "leads": [
    {
      "firstName": "Jane",
      "lastName": "Smith",
      "profileUrl": "https://linkedin.com/in/janesmith",
      "emailAddress": "jane@company.com",
      "companyName": "Acme Corp",
      "jobTitle": "VP of Sales",
      "customFields": {
        "industry": "SaaS",
        "company_size": "50-200",
        "pain_point": "Lead generation"
      }
    },
    {
      "firstName": "John",
      "lastName": "Doe",
      "profileUrl": "https://linkedin.com/in/johndoe",
      "companyName": "Tech Startup Inc"
    }
  ]
}
```

**Response:**
```json
{
  "success": true,
  "leads_added": 2,
  "leads": [
    {
      "id": "lead_101",
      "name": "Jane Smith",
      "status": "added"
    },
    {
      "id": "lead_102",
      "name": "John Doe",
      "status": "added"
    }
  ],
  "errors": []
}
```

**Field Details:**
- `firstName` (required): First name
- `lastName` (optional): Last name
- `profileUrl` (required): LinkedIn profile URL (must be valid format)
- `emailAddress` (optional): Email for enrichment
- `companyName` (optional): Company name for personalization
- `jobTitle` (optional): Job title for targeting
- `customFields` (optional): Any custom data for personalization in messages

**When to use:**
- Add new prospects to campaigns
- Bulk import leads from CSV/database
- Trigger automated LinkedIn outreach

---

### Get Lead by Profile URL
```
GET /api/public/leads/{profile_url}
```
**What it does:** Retrieves detailed information about a specific lead using their LinkedIn profile URL

**Path Parameters:**
- `profile_url`: URL-encoded LinkedIn profile URL

**Response:**
```json
{
  "id": "lead_789",
  "name": "Jane Smith",
  "linkedin_url": "https://linkedin.com/in/janesmith",
  "email": "jane@company.com",
  "company": "Acme Corp",
  "job_title": "VP of Sales",
  "status": "replied",
  "campaign_id": "campaign_123",
  "connection_sent_at": "2025-01-16T09:00:00Z",
  "connected_at": "2025-01-17T14:30:00Z",
  "messages_sent": 2,
  "messages_received": 1,
  "last_message_at": "2025-01-18T10:00:00Z"
}
```

**When to use:**
- Check lead status before adding to campaign
- Verify if lead already exists
- Get detailed lead history

---

### Get Leads from Campaign
```
POST /api/public/campaigns/{campaign_id}/leads
```
**What it does:** Retrieves all leads in a specific campaign with filtering and pagination

**Path Parameters:**
- `campaign_id`: Campaign ID

**Optional Parameters:**
- `offset`: Pagination offset
- `limit`: Number of results
- `status`: Filter by lead status (pending, connected, replied, etc.)

**When to use:**
- Export leads from campaign
- Filter leads by status
- Analyze campaign lead data

---

## 5. Messaging Endpoints

### Send Direct Message to Lead
```
POST /api/public/messages/send
```
**What it does:** Sends a direct LinkedIn message to a specific lead (must be connected)

**Request Body:**
```json
{
  "lead_id": "lead_789",
  "message": "Hi Jane, following up on our previous conversation..."
}
```

**Response:**
```json
{
  "success": true,
  "message_id": "msg_456",
  "sent_at": "2025-01-20T10:30:00Z"
}
```

**When to use:**
- Manual one-off messages outside campaign sequence
- Custom follow-ups based on external events
- Personalized messages triggered by other systems

---

### Get Conversations
```
GET /api/public/conversations
```
**What it does:** Retrieves LinkedIn message conversations with advanced filtering

**Optional Parameters:**
- `offset`: Pagination
- `limit`: Results per page
- `has_unread`: Filter by unread status (true/false)
- `replied`: Filter by reply status
- `lead_id`: Filter by specific lead

**Response:**
```json
{
  "conversations": [
    {
      "id": "conv_123",
      "lead_id": "lead_789",
      "lead_name": "Jane Smith",
      "last_message": "Thanks for reaching out!",
      "last_message_at": "2025-01-18T10:00:00Z",
      "unread": true,
      "message_count": 3,
      "messages": [
        {
          "id": "msg_1",
          "from": "me",
          "text": "Hi Jane, I saw...",
          "sent_at": "2025-01-16T09:00:00Z"
        },
        {
          "id": "msg_2",
          "from": "lead",
          "text": "Thanks for reaching out!",
          "sent_at": "2025-01-18T10:00:00Z"
        }
      ]
    }
  ]
}
```

**When to use:**
- Check for new replies
- Export conversation history
- Monitor unread messages
- Build custom reply detection logic

---

### Get Message Templates
```
GET /api/public/templates
```
**What it does:** Retrieves saved message templates from your HeyReach account

**Response:**
```json
{
  "templates": [
    {
      "id": "template_123",
      "name": "Connection Request - Sales",
      "content": "Hi {{firstName}}, I noticed you work at {{company}}...",
      "type": "connection_request"
    }
  ]
}
```

**When to use:**
- Retrieve templates for reuse in campaigns
- Audit message templates
- Sync templates across systems

---

## 6. Social Actions Endpoints

### Perform LinkedIn Social Action
```
POST /api/public/social-actions
```
**What it does:** Performs LinkedIn social actions (like, follow, view profile) for engagement

**Request Body:**
```json
{
  "action": "like",
  "target_url": "https://linkedin.com/posts/janesmith-12345",
  "sender_id": "account_123"
}
```

**Supported Actions:**
- `like`: Like a post or article
- `follow`: Follow a LinkedIn profile
- `view`: View a LinkedIn profile (increases visibility)

**Response:**
```json
{
  "success": true,
  "action": "like",
  "performed_at": "2025-01-20T11:00:00Z"
}
```

**When to use:**
- Warm up prospects before connection request
- Engage with content to build familiarity
- Automated engagement campaigns

---

## 7. Analytics & Statistics Endpoints

### Get Campaign Statistics
```
GET /api/public/stats
```
**What it does:** Returns comprehensive analytics and performance metrics across all campaigns

**Optional Parameters:**
- `campaign_id`: Filter by specific campaign
- `date_from`: Start date for analytics period
- `date_to`: End date for analytics period

**Response:**
```json
{
  "total_campaigns": 10,
  "total_leads": 1500,
  "total_connections_sent": 1200,
  "total_connections_accepted": 540,
  "total_messages_sent": 540,
  "total_replies": 135,
  "acceptance_rate": 45.0,
  "reply_rate": 25.0,
  "by_campaign": [
    {
      "campaign_id": "campaign_123",
      "campaign_name": "Q1 Outreach",
      "connections_sent": 300,
      "connections_accepted": 135,
      "replies": 34,
      "acceptance_rate": 45.0,
      "reply_rate": 25.2
    }
  ]
}
```

**When to use:**
- Generate performance reports
- Compare campaign effectiveness
- Track KPIs and ROI
- Optimize outreach strategy

---

### Get Campaign Performance Metrics
```
GET /api/public/campaigns/{id}/metrics
```
**What it does:** Detailed performance metrics for a specific campaign

**Response:**
```json
{
  "campaign_id": "campaign_123",
  "metrics": {
    "total_leads": 150,
    "connection_requests_sent": 150,
    "connection_requests_pending": 55,
    "connections_accepted": 70,
    "connections_declined": 25,
    "messages_sent": 70,
    "replies_received": 18,
    "positive_replies": 14,
    "negative_replies": 4,
    "acceptance_rate": 46.7,
    "reply_rate": 25.7,
    "conversion_rate": 20.0
  },
  "daily_breakdown": [
    {
      "date": "2025-01-15",
      "connections_sent": 20,
      "connections_accepted": 8,
      "replies": 2
    }
  ]
}
```

**When to use:**
- Deep analysis of campaign performance
- Identify best-performing days/times
- A/B test message variations

---

## 8. Validation & Health Endpoints

### Validate API Request
```
POST /api/public/validate
```
**What it does:** Validates request data before making actual API calls (useful for testing)

**Request Body:** Any valid HeyReach API request body

**Response:**
```json
{
  "valid": true,
  "errors": []
}
```
or
```json
{
  "valid": false,
  "errors": [
    "Invalid LinkedIn URL format",
    "Missing required field: firstName"
  ]
}
```

**When to use:**
- Validate CSV imports before processing
- Test request formatting
- Prevent API errors

---

### Health Check
```
GET /api/public/health
```
**What it does:** Returns API health status (useful for monitoring)

**Response:**
```json
{
  "status": "healthy",
  "version": "2.1.0",
  "timestamp": "2025-01-20T12:00:00Z"
}
```

**When to use:**
- Monitor API availability
- Deployment health checks
- Incident detection

---

## Summary Table: All Endpoints by Category

### Authentication
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/public/auth/CheckApiKey` | POST | Validate API key |

### LinkedIn Accounts
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/public/li_account/GetAll` | POST | Get connected LinkedIn accounts |
| `/api/public/senders/{id}/network` | GET | Get sender's network profiles |

### Campaigns
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/public/campaigns/GetAll` | POST | Get all campaigns with leads & stats |
| `/api/public/campaigns/active` | GET | Get active campaigns ready for leads |
| `/api/public/campaigns/{id}` | GET | Get specific campaign details |
| `/api/public/campaigns/{id}/status` | PATCH | Pause/resume campaign |
| `/api/public/campaigns/pause-lead` | POST | Pause specific lead |
| `/api/public/campaigns/{id}/metrics` | GET | Get campaign performance metrics |

### Lists & Leads
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/public/lists` | GET | Get all lists |
| `/api/public/lists` | POST | Create new list |
| `/api/public/list/AddLeadsToListV2` | POST | Add leads to campaign ⭐ |
| `/api/public/leads/{profile_url}` | GET | Get lead details |
| `/api/public/campaigns/{id}/leads` | POST | Get campaign leads |

### Messaging
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/public/messages/send` | POST | Send direct message |
| `/api/public/conversations` | GET | Get message conversations |
| `/api/public/templates` | GET | Get message templates |

### Social Actions
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/public/social-actions` | POST | Like/follow/view profiles |

### Analytics
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/public/stats` | GET | Get overall statistics |

### Validation
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/public/validate` | POST | Validate request data |
| `/api/public/health` | GET | API health check |

---

## Key Endpoints for Your Use Case

For your multi-channel outreach system, focus on these:

1. ✅ `POST /api/public/list/AddLeadsToListV2` - Add contacts to LinkedIn campaign
2. ✅ `POST /api/public/campaigns/GetAll` - Check for replies
3. ✅ `POST /api/public/campaigns/pause-lead` - Stop outreach when reply on email
4. ✅ `GET /api/public/conversations` - Alternative for reply detection
5. ✅ `POST /api/public/auth/CheckApiKey` - Verify setup

---

## Sources

- [HeyReach API Documentation](https://documenter.getpostman.com/view/23808049/2sA2xb5F75)
- [HeyReach API - Pipedream](https://pipedream.com/apps/heyreach)
- [HeyReach MCP Server - GitHub](https://github.com/bcharleson/heyreach-mcp)
- [HeyReach Integration Guide - Clay](https://www.clay.com/university/guide/heyreach-integration-overview)
- [HeyReach Help Center - API & Webhooks](https://help.heyreach.io/en/collections/10421883-heyreach-mcp-api-webhooks)
