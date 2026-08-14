# DevVerse AI Lead Intelligence — V1
## Personal-Use Lead Generation System

> **Goal:** Build a local-first lead intelligence application that helps DevVerse find, qualify, prioritize, and contact high-value prospects.  
> **Immediate objective:** Use the tool to help acquire the first 5 clients.  
> **Future objective:** After the tool proves useful, convert the same architecture into a multi-tenant SaaS.

---

# 1. Product Vision

This is NOT just a business scraper.

The application should answer:

1. Which businesses are potential clients?
2. How good is each lead?
3. What problem/opportunity does the business have?
4. Which DevVerse service is the best fit?
5. Why should I contact this business?
6. What should I say when contacting it?
7. What is the current status of the lead?

Core workflow:

```text
Niche + Location
       ↓
Business Discovery
       ↓
Business Data
       ↓
Website Analysis
       ↓
AI Opportunity Detection
       ↓
Lead Score (0–100)
       ↓
Service Recommendation
       ↓
Personalized Outreach / Call Script
       ↓
Manual Contact
       ↓
CRM Status
       ↓
Meeting
       ↓
Client
```

The system must optimize for:

> **QUALITY OF LEADS > QUANTITY OF LEADS**

---

# 2. Initial User

The initial user is the owner/operator of:

**DevVerse**

Initial services:

- AI Receptionist
- AI Chatbot
- AI-powered Websites
- Website Redesign
- Appointment Automation
- Lead Automation
- CRM Automation
- WhatsApp Automation
- AI Voice Agent
- Customer Support Automation

Services must be configurable later.

---

# 3. V1 Scope

## MUST BUILD

1. Dashboard
2. Lead search
3. Business discovery
4. Business database
5. Website analysis
6. AI opportunity detection
7. Lead scoring
8. Service recommendation
9. Lead detail page
10. Outreach generator
11. Call-script generator
12. Follow-up generator
13. Lead status tracking
14. Notes
15. Activity history
16. Search/filter/sort
17. Basic dashboard statistics
18. Local execution
19. Demo/seed data
20. Proper error handling

## DO NOT BUILD YET

Do NOT build:

- Stripe
- Subscription plans
- Public registration
- Multi-user dashboard
- Team management
- White-label
- Automated mass email
- Automated LinkedIn messaging
- AI voice calling
- Mobile app
- Advanced CRM integrations
- Enterprise features
- Cloud deployment
- Complex analytics

The current purpose is to help one user get the first 5 clients.

---

# 4. Local-First Requirement

The application must run on the user's own computer.

Expected local setup:

```text
Frontend:
http://localhost:3000

Backend:
http://localhost:8000
```

The application must NOT require cloud hosting for V1.

Do not require:

- AWS
- Azure
- Vercel
- Render
- Paid VPS
- Domain

Use `.env` for secrets.

---

# 5. Recommended Tech Stack

## Frontend

- Next.js
- React
- TypeScript
- Tailwind CSS
- shadcn/ui
- Lucide icons

## Backend

- Python
- FastAPI
- Pydantic
- SQLAlchemy

## Database

- PostgreSQL

For very early development, SQLite may be used temporarily if necessary, but keep the database layer compatible with PostgreSQL.

## Website analysis

- Playwright

## AI

Create an AI provider abstraction supporting:

- OpenAI
- Gemini

Do not hard-code AI calls throughout the project.

## Business data

Use a legitimate business-data provider such as Google Maps Platform / Places API.

DO NOT scrape the Google Maps consumer website directly.

---

# 6. High-Level Architecture

```text
                 LOCAL APPLICATION
                       │
        ┌──────────────┴──────────────┐
        │                             │
        ▼                             ▼
 Next.js Frontend                FastAPI Backend
        │                             │
        │                 ┌───────────┼───────────┐
        │                 │           │           │
        │                 ▼           ▼           ▼
        │              Places     Website       AI
        │               Service   Analyzer     Service
        │                 │        Playwright     │
        │                 │           │           │
        └─────────────────┴───────────┴───────────┘
                                  │
                                  ▼
                              PostgreSQL
```

---

# 7. Folder Structure

Create a clean monorepo-style structure:

```text
devverse-lead-intelligence/
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── lib/
│   ├── hooks/
│   ├── types/
│   ├── public/
│   ├── package.json
│   └── ...
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   │
│   │   ├── api/
│   │   │   ├── routes/
│   │   │   │   ├── leads.py
│   │   │   │   ├── search.py
│   │   │   │   ├── outreach.py
│   │   │   │   ├── services.py
│   │   │   │   └── dashboard.py
│   │   │   └── ...
│   │   │
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── repositories/
│   │   ├── services/
│   │   │   ├── places/
│   │   │   ├── website/
│   │   │   ├── ai/
│   │   │   ├── scoring/
│   │   │   ├── opportunities/
│   │   │   └── outreach/
│   │   │
│   │   ├── workers/
│   │   ├── utils/
│   │   └── tests/
│   │
│   ├── requirements.txt
│   └── ...
│
├── docs/
│
├── .env.example
├── .gitignore
├── README.md
└── ...
```

Keep business logic out of API route files.

---

# 8. Dashboard

Create a professional productivity-focused dashboard.

Display:

- Total Leads
- Hot Leads
- High Priority Leads
- Medium Leads
- Contacted
- Replies
- Meetings
- Proposals
- Won Clients

Also display:

- Top leads
- Recent leads
- Follow-ups due
- Recommended actions
- Lead distribution

Example:

```text
DEVVERSE AI LEAD INTELLIGENCE

Total Leads        487
🔥 Hot Leads        47
🟢 High Priority    83
🟡 Medium          126

Contacted           51
Replies              8
Meetings             3
Won                  1

[ FIND NEW LEADS ]
```

---

# 9. Find Leads Page

Create a simple search form.

Fields:

- Niche
- Country
- State/Region
- City
- Radius
- Maximum results

Example:

```text
Niche:
Dental Clinics

Country:
United States

State:
Texas

City:
Houston

Results:
100

[ FIND HIGH-VALUE LEADS ]
```

When clicked:

1. Search business data.
2. Save businesses.
3. Remove duplicates.
4. Queue website analysis.
5. Analyze websites.
6. Detect opportunities.
7. Calculate lead score.
8. Show results.

Show progress:

```text
Businesses discovered: 67/100
Websites analyzed: 43/67
AI analysis: 38/43
Qualified leads: 19
```

The UI must not freeze during long operations.

---

# 10. Business Discovery

Retrieve available information such as:

- Business name
- Category
- Address
- City
- Region
- Country
- Phone
- Website
- Rating
- Review count
- Opening hours
- Latitude
- Longitude
- Place ID

Use stable identifiers such as Place ID to reduce duplicates.

Do not claim that every field will always be available.

Handle missing data gracefully.

---

# 11. Website Analyzer

Use Playwright.

For each business with a website:

Analyze a controlled number of pages.

Default maximum:

**10 pages per website**

Prioritize:

- Homepage
- About
- Services
- Contact
- Booking
- FAQ

Extract:

- Page title
- Headings
- Relevant text
- Links
- Buttons
- Forms
- Booking links
- Phone numbers
- Email addresses
- Social links
- Chat widget indicators
- CTA indicators
- WhatsApp links
- Appointment links

Detect useful signals:

- HTTPS
- Mobile/responsive signals
- Contact form
- Booking system
- Chat widget
- WhatsApp
- Appointment software links
- Strong/weak CTA
- Lead capture

Implement:

- Timeout
- Retry limit
- Page limit
- Error handling
- Caching

One broken website must not stop the entire lead search.

---

# 12. Important AI Accuracy Rule

Never make unsupported claims.

Bad:

> "This business definitely has no AI receptionist."

Good:

> "No AI receptionist was detected on the pages analyzed."

Bad:

> "This website is exactly 7 years old."

Good:

> "The website appears outdated based on detected design and technology signals."

Every AI finding should include:

- Finding
- Evidence
- Confidence

Example:

```text
Finding:
No AI chatbot detected

Evidence:
No chatbot widget or conversational interface was detected
on the analyzed pages.

Confidence:
88%
```

---

# 13. Website Quality Score

Create a website score from 0–100.

Evaluate:

- Mobile experience
- Navigation
- CTA clarity
- Contact accessibility
- Booking availability
- Service clarity
- Modernity signals
- Lead capture
- Trust elements
- Basic performance signals where technically available

Example:

```text
Website Quality: 61/100

Mobile: 72
CTA: 48
Lead Capture: 55
Booking: 20
```

Do not pretend to provide a laboratory-accurate performance score unless actual performance metrics are measured.

---

# 14. AI Opportunity Detection

The AI should detect opportunities relevant to DevVerse.

## Website opportunities

- Website redesign
- Weak mobile experience
- Weak CTA
- Poor lead capture

## AI opportunities

- AI chatbot
- AI receptionist
- AI customer support
- AI voice agent

## Automation opportunities

- Appointment automation
- Lead automation
- CRM automation
- WhatsApp automation

Each opportunity must include:

- Service
- Priority
- Reason
- Evidence
- Confidence

Example:

```text
AI Receptionist

Priority:
HIGH

Reason:
No conversational assistant was detected and the business
appears to have an opportunity for automated inquiry handling.

Confidence:
91%
```

---

# 15. Lead Scoring

Create a transparent 0–100 score.

Suggested weighting:

```text
Business Quality          10
Market Fit                10
Website Opportunity       15
AI Opportunity            15
Automation Opportunity    15
Service Fit               10
Business Value            10
Contactability            10
Location Fit               5
-----------------------------
TOTAL                     100
```

Priority:

```text
90–100 = 🔥 HOT
75–89  = 🟢 HIGH
60–74  = 🟡 MEDIUM
40–59  = ⚪ LOW
0–39   = 🔴 SKIP
```

Display the complete score breakdown.

Example:

```text
Lead Score: 93

Business Quality: 9/10
Market Fit: 10/10
Website Opportunity: 14/15
AI Opportunity: 15/15
Automation: 14/15
Service Fit: 10/10
Business Value: 9/10
Contactability: 8/10
Location Fit: 4/5
```

The scoring system must be configurable later.

---

# 16. Recommended Action

Each lead should have:

- Score
- Priority
- Confidence
- Recommended action

Actions:

- CALL TODAY
- CONTACT TODAY
- RESEARCH MORE
- LOW PRIORITY
- SKIP

Example:

```text
ABC Dental
94/100 🔥 HOT

Recommended Action:
CALL TODAY
```

---

# 17. Lead Detail Page

Create:

```text
/leads/[id]
```

Sections:

1. Business Overview
2. Contact Information
3. Website
4. Website Quality
5. AI Analysis
6. Problems Detected
7. Opportunities
8. Lead Score
9. Score Breakdown
10. Recommended Services
11. Why This Lead?
12. Outreach Generator
13. Call Script
14. Follow-up
15. Notes
16. Lead Status
17. Activity Timeline

Example:

```text
ABC Dental

94/100 🔥 HOT

WHY CONTACT THIS BUSINESS?

✓ Strong local presence
✓ High review activity
✓ Website exists
✓ No AI receptionist detected
✓ No automated booking detected
✓ Potential automation opportunity

BEST OFFER:

AI Receptionist + Appointment Automation
```

---

# 18. Service Recommendation Engine

Store DevVerse services in the database.

Default services:

- AI Receptionist
- AI Chatbot
- AI Website
- Website Redesign
- Appointment Automation
- Lead Automation
- CRM Automation
- WhatsApp Automation
- AI Voice Agent

For each lead, recommend the top 1–3 services.

Example:

```text
1. AI Receptionist — HIGH
2. Appointment Automation — HIGH
3. Website Redesign — MEDIUM
```

Always explain why.

---

# 19. Outreach Generator

Create buttons:

- Generate Email
- Generate LinkedIn Message
- Generate Instagram DM
- Generate Call Script
- Generate Follow-up

Messages must use verified/analyzed information:

- Business name
- Location
- Actual website observations
- Detected opportunity
- Recommended service

Do NOT invent facts.

Tone:

- Professional
- Short
- Human
- Consultative
- Non-spammy

Do not implement automated mass sending in V1.

The user must review and send messages manually.

---

# 20. Call Script Generator

Generate:

1. Opening
2. Reason for calling
3. Specific observation
4. Discovery question
5. Value proposition
6. CTA

Example:

```text
Hi, is this ABC Dental?

My name is Abdul from DevVerse.

I was researching dental practices in Houston and noticed
your clinic has a strong online presence.

I noticed that I couldn't detect an automated assistant
handling patient inquiries on your website.

Can I ask how you're currently handling those inquiries
outside office hours?
```

Keep it natural and non-aggressive.

---

# 21. Lead CRM

Statuses:

```text
NEW
QUALIFIED
CONTACTED
REPLIED
MEETING
PROPOSAL
WON
LOST
```

Allow:

- Status changes
- Notes
- Last contacted date
- Next follow-up
- Contact method
- Activity history

---

# 22. Follow-Up

V1 should NOT automatically send messages.

Instead:

```text
ABC Dental

Last Contact:
August 13

Next Follow-up:
August 15

Status:
CONTACTED

[ GENERATE FOLLOW-UP ]
```

Generate a concise personalized follow-up.

---

# 23. Lead Search / Filters

Search by:

- Business name

Filters:

- Lead score
- Priority
- Location
- Niche
- Website quality
- AI opportunity
- Recommended service
- Lead status

Sort by:

- Highest score
- Lowest score
- Newest
- Review count
- Rating

---

# 24. Settings

Create settings for:

## Business

Name:

DevVerse

## Services

Add/edit/remove services.

## AI

- Provider
- Model
- Temperature if supported
- Analysis limits

## Lead Scoring

Allow editing weights later.

---

# 25. Database Models

Use PostgreSQL.

Create models/tables:

```text
users
workspaces
businesses
leads
website_analyses
ai_findings
opportunities
lead_scores
services
outreach_messages
activities
follow_ups
search_jobs
```

Even though V1 is one-user, include `workspace_id` where appropriate so future SaaS conversion is easier.

---

# 26. API Endpoints

Create clean FastAPI endpoints.

Examples:

```text
POST   /api/leads/search

GET    /api/leads

GET    /api/leads/{id}

POST   /api/leads/{id}/analyze

POST   /api/leads/{id}/generate-outreach

POST   /api/leads/{id}/generate-call-script

POST   /api/leads/{id}/generate-followup

PATCH  /api/leads/{id}/status

GET    /api/dashboard/stats

GET    /api/services

POST   /api/services

PATCH  /api/services/{id}
```

Keep:

- routers
- schemas
- models
- repositories
- services

separate.

---

# 27. AI Provider Architecture

Create:

```text
AIProvider
   │
   ├── OpenAIProvider
   │
   └── GeminiProvider
```

Methods:

```text
analyze_business()
analyze_website()
detect_opportunities()
generate_outreach()
generate_call_script()
generate_followup()
```

Do not hard-code AI calls throughout the application.

---

# 28. Background Processing

Long operations should be handled asynchronously/backgrounded.

Example:

```text
Search 100 businesses
        ↓
Create search job
        ↓
Discover businesses
        ↓
Queue website analysis
        ↓
Analyze websites
        ↓
Queue AI analysis
        ↓
Calculate scores
        ↓
Update dashboard
```

For the first local version, a lightweight background job system is acceptable.

If Redis/Celery is introduced, keep it optional for development.

---

# 29. API Cost Control

This is a personal-use application.

Optimize costs.

Do not send entire websites blindly to AI.

First extract useful information.

Use:

- Page limits
- Character/token limits
- Caching
- Deduplication
- Analysis reuse
- Re-analysis only on request
- API quota awareness

Store analysis results.

Do not analyze the same website repeatedly without a reason.

---

# 30. Responsible Data Collection

Use legitimate APIs/services.

Do NOT:

- Scrape the Google Maps consumer website
- Bypass CAPTCHA
- Bypass authentication
- Bypass paywalls
- Circumvent technical access controls
- Crawl websites aggressively
- Ignore applicable website/API terms

Use official/licensed business data sources where possible.

Implement reasonable:

- Timeouts
- Retries
- Rate limits
- Page limits

---

# 31. Security

Never hard-code API keys.

Use `.env`.

Example:

```text
GOOGLE_MAPS_API_KEY=
OPENAI_API_KEY=
GEMINI_API_KEY=
DATABASE_URL=
```

Never expose secret keys to frontend code.

Validate API inputs.

Sanitize website content before displaying it.

---

# 32. UI/UX

Design as a modern AI productivity application.

Style:

- Clean
- Professional
- Minimal
- Data-focused
- Responsive
- Fast

Use:

- Sidebar
- Cards
- Tables
- Badges
- Score indicators
- Progress bars
- Filters
- Search
- Charts where useful

Make lead score visually obvious:

```text
94/100 🔥 HOT
```

Avoid excessive animation.

---

# 33. Demo Data

Create 10 clearly fictional/demo businesses.

Label them:

```text
DEMO DATA
```

Never present fictional businesses as real.

Demo mode should allow the dashboard to work without spending API credits.

---

# 34. Error Handling

Handle:

- Missing API keys
- Invalid API keys
- API rate limits
- Google API errors
- AI API errors
- Website unavailable
- Website timeout
- Invalid URL
- Missing website
- Missing phone
- Missing email
- JavaScript-heavy sites
- Duplicate businesses

One failure must not stop the entire search.

Mark failed analysis appropriately and continue.

---

# 35. Testing

Test:

- Business search
- Duplicate detection
- Website analysis
- Missing website
- Invalid website
- AI failure
- API failure
- Lead scoring
- Service matching
- Outreach generation
- Lead status
- Dashboard statistics

Create unit tests for:

- Lead scoring
- Service matching
- Validation

---

# 36. Development Order

Do NOT build everything blindly at once.

Follow this order:

## STEP 1
Analyze requirements.

## STEP 2
Show architecture.

## STEP 3
Create folder structure.

## STEP 4
Create database schema.

## STEP 5
Create backend foundation.

## STEP 6
Create business discovery service.

## STEP 7
Create website analyzer.

## STEP 8
Create AI service.

## STEP 9
Create opportunity detection.

## STEP 10
Create lead scoring.

## STEP 11
Create dashboard.

## STEP 12
Create Find Leads page.

## STEP 13
Create Leads page.

## STEP 14
Create Lead Detail page.

## STEP 15
Create outreach generator.

## STEP 16
Create call script generator.

## STEP 17
Create CRM/status tracking.

## STEP 18
Create demo data.

## STEP 19
Run tests.

## STEP 20
Run an end-to-end local test.

Do not move forward while a major previous step is broken.

---

# 37. Acceptance Test

The V1 is complete only when this workflow works:

```text
Open localhost
       ↓
Enter:
Dental Clinics
Houston, Texas
       ↓
Search
       ↓
Receive businesses
       ↓
Analyze websites
       ↓
See website analysis
       ↓
See AI findings
       ↓
See lead score
       ↓
See score breakdown
       ↓
See recommended DevVerse service
       ↓
See "Why This Lead?"
       ↓
Generate outreach
       ↓
Generate call script
       ↓
Change status
       ↓
Add notes
       ↓
See dashboard update
```

---

# 38. Core Product Principle

Every feature must support this goal:

> **Help DevVerse identify businesses that are likely to need its services and make it easier to turn those prospects into real conversations and clients.**

Do NOT optimize only for number of leads.

Optimize for:

```text
Relevant businesses
+
Strong opportunity
+
High service fit
+
Good contactability
=
High-value lead
```

---

# 39. Future SaaS Readiness

Do not implement these now, but keep the architecture ready for:

- Authentication
- Multi-tenancy
- Subscription plans
- Stripe
- Usage limits
- Teams
- Workspaces
- Email integrations
- CRM integrations
- Campaigns
- Automated follow-ups
- Advanced analytics
- White-label
- API access

The V1 must remain simple.

---

# 40. Final Product Experience

The ideal experience:

```text
I open DevVerse AI Lead Intelligence.

I enter:

Dental Clinics
Houston

I click:

FIND HIGH-VALUE LEADS

The application finds businesses.

It analyzes their websites.

It returns:

ABC Dental
94/100 🔥 HOT

Problems:

- No AI receptionist detected
- No automated booking detected
- Weak lead capture

Recommended:

AI Receptionist
Appointment Automation

Why contact:

- Strong local presence
- High review activity
- Clear automation opportunity

Recommended action:

CALL TODAY

I click:

GENERATE CALL SCRIPT

Then:

GENERATE OUTREACH

I manually contact the business.

I update:

CONTACTED

Later:

MEETING

Then:

WON
```

---

# 41. Definition of Success

The V1 is NOT successful because it finds 10,000 businesses.

The V1 is successful if it helps the owner:

- Find relevant prospects faster
- Identify real opportunities
- Prioritize the best leads
- Know what service to offer
- Personalize outreach
- Track conversations
- Get the first 5 clients

---

# 42. IMPORTANT INSTRUCTION TO THE CODING AGENT

Before generating large amounts of code:

1. Inspect the complete requirements.
2. Propose the architecture.
3. Show the folder structure.
4. Show database schema.
5. Show API architecture.
6. Show implementation phases.
7. Then start implementation.

Do not ask unnecessary questions if the requirement is already clear.

Make sensible engineering decisions.

Do not add unnecessary features.

Build the simplest robust V1 that can actually be used.

At the end of each major implementation phase:

- Run tests
- Check errors
- Fix errors
- Confirm the feature works
- Continue

The immediate goal is:

# GET THE FIRST 5 DEVVERSE CLIENTS

The SaaS product comes later.
