# Email Templates for Instantly

## Intro Email (Sequence Step 1)

**Subject Line Options:**
- `Quick question about {{company}}`
- `{{name}} - thought of you`
- `Idea for {{company}}`

**Email Body:**

```
Hi {{firstName}},

I came across {{company}} and noticed [SPECIFIC OBSERVATION ABOUT THEIR COMPANY].

We've been helping companies like {{company}} [YOUR VALUE PROPOSITION]. For example, we helped [SIMILAR COMPANY] achieve [SPECIFIC RESULT].

Would this be relevant for {{company}}?

If so, I'd love to share a quick 2-minute example. Are you the right person to discuss this with?

Best,
[Your Name]
[Your Title]
[Your Company]
```

---

## Follow-up Email (Sequence Step 2 - Send after 4-5 days)

**Subject Line:** `Re: Quick question about {{company}}`

**Email Body:**

```
Hi {{firstName}},

I know you're busy, so I'll keep this brief.

I sent you a note earlier this week about [YOUR VALUE PROPOSITION].

Just wanted to check:
- Is this on your radar at all?
- If not, who would be the right person to talk to?

Either way, would love to hear your thoughts.

Thanks,
[Your Name]

P.S. Here's a quick [CASE STUDY LINK / RESOURCE] if you want to see how it works.
```

---

## Best Practices for Cold Email

1. **Subject Line**: Keep it short, personal, and intriguing (3-6 words)
2. **First Line**: Reference something specific about them/their company
3. **Value Prop**: Focus on outcomes, not features
4. **Social Proof**: Include brief example of similar company
5. **CTA**: Ask a yes/no question or offer choice
6. **Length**: Keep under 100 words
7. **Follow-up**: Send 4-5 days later, reference previous email
8. **Timing**: Send Tuesday-Thursday, 8am-10am in their timezone

---

## Email Deliverability Tips

1. **Warm up your email**: Use Instantly's warmup feature
2. **Personalization**: Always use at least {{firstName}} and {{company}}
3. **Avoid spam words**: Free, guarantee, limited time, act now, etc.
4. **No attachments**: Link to resources instead
5. **Plain text**: Avoid heavy HTML formatting
6. **One CTA**: Don't give multiple options
7. **Unsubscribe link**: Always include (Instantly adds this automatically)

---

## Variables Available in Instantly

Based on your CSV import:
- `{{firstName}}` - First name (auto-split from name)
- `{{lastName}}` - Last name (auto-split from name)
- `{{email}}` - Email address
- `{{company}}` - Company name
- `{{customField1}}` - Custom field 1 from CSV
- `{{customField2}}` - Custom field 2 from CSV

---

## A/B Testing

Test these elements:
1. Subject line (test 3-4 variations)
2. First line (different hooks)
3. Email length (short vs. longer with more context)
4. CTA (question vs. call booking link)
5. Social proof (specific numbers vs. general results)

Aim for:
- **Open rate**: >40%
- **Reply rate**: >5%
- **Positive reply rate**: >2%

---

## Setting Up in Instantly

### Campaign Setup Steps:

1. **Create Campaign** in Instantly dashboard
2. **Add Sequence Steps**:
   - Step 1: Intro email (Day 0)
   - Step 2: Follow-up email (Day 4-5)
3. **Configure Settings**:
   - Daily send limit: 50-100 per account (start conservative)
   - Time zone: Recipient's timezone if known
   - Sending window: 8am - 5pm (their time)
   - Skip weekends: Yes
4. **Add Variables**: Map your CSV columns to Instantly variables
5. **Test**: Send to yourself first!
6. **Import**: Use the n8n workflow to add leads to this campaign

### Campaign ID

Once created, get your Campaign ID from the URL:
```
https://app.instantly.ai/app/campaigns/{CAMPAIGN_ID}
```

Copy this CAMPAIGN_ID to your n8n environment variables.
