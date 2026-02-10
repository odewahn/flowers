# Exercise Deep Dive: Config Schema & Validation (AWS Version)

## The Big Picture

**What is this?** One practice exercise from the AI Flower framework that teaches engineers how to use AI to make AWS configuration safe and environment-proof.

**Why does it matter?** AWS config bugs cause production incidents. This exercise teaches you to catch them before they ship.

**Time commitment:** 20-30 minutes

**What you'll create:** A reusable template for validating AWS config in any project

---

## The Problem This Solves

### Before (Common Mistake)

```javascript
// src/services/email.js
const { SESClient, SendEmailCommand } = require('@aws-sdk/client-ses');

async function sendWelcomeEmail(toEmail) {
  // ❌ Region hardcoded
  const client = new SESClient({ region: 'us-east-1' });

  // ❌ Source email hardcoded, not validated
  const fromEmail = "noreply@example.com";

  // ❌ No configuration validation
  const command = new SendEmailCommand({
    Source: fromEmail,
    Destination: { ToAddresses: [toEmail] },
    Message: {
      Subject: { Data: 'Welcome!' },
      Body: { Text: { Data: 'Welcome to our service!' } }
    }
  });

  try {
    await client.send(command);
    return true;
  } catch (error) {
    // ❌ Fails silently in production if SES not configured
    console.error(error);
    return false;
  }
}
```

**Problems:**
- Hardcoded region → breaks when deploying to other regions
- No IAM role validation → silent failures if permissions wrong
- Source email not verified in SES → runtime error in production
- No timeout configuration → hangs indefinitely
- Works in one AWS account, breaks in others

### After (Using This Exercise)

```javascript
// src/config/index.js - Load ONCE at startup
const { SESClient } = require('@aws-sdk/client-ses');

function loadConfig() {
  const config = {
    aws: {
      region: process.env.AWS_REGION,
      accountId: process.env.AWS_ACCOUNT_ID,
      ses: {
        sourceEmail: process.env.SES_SOURCE_EMAIL,
        configurationSetName: process.env.SES_CONFIG_SET,
        timeoutMs: parseInt(process.env.SES_TIMEOUT_MS || '10000')
      }
    }
  };

  // ✅ VALIDATE before app starts
  validateAwsConfig(config);

  // ✅ Verify SES email is actually verified in AWS
  await verifySesConfiguration(config);

  return config;
}

function validateAwsConfig(config) {
  // Fail fast if required fields missing
  if (!config.aws.region) {
    throw new Error('AWS_REGION is required');
  }

  if (!config.aws.ses.sourceEmail) {
    throw new Error('SES_SOURCE_EMAIL is required');
  }

  // Validate region format
  const validRegions = ['us-east-1', 'us-west-2', 'eu-west-1', /* ... */];
  if (!validRegions.includes(config.aws.region)) {
    throw new Error(`Invalid AWS_REGION: ${config.aws.region}`);
  }

  // Validate email format
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailRegex.test(config.aws.ses.sourceEmail)) {
    throw new Error(`Invalid SES_SOURCE_EMAIL format`);
  }
}

// src/services/email.js - Receive as dependency
class EmailService {
  constructor(config) {  // ✅ Explicit dependency
    this.config = config.aws.ses;
    this.client = new SESClient({
      region: config.aws.region,
      requestHandler: {
        requestTimeout: config.aws.ses.timeoutMs
      }
    });
  }

  async sendWelcomeEmail(toEmail) {
    // ✅ Config is guaranteed valid
    const command = new SendEmailCommand({
      Source: this.config.sourceEmail,
      ConfigurationSetName: this.config.configurationSetName,
      Destination: { ToAddresses: [toEmail] },
      Message: {
        Subject: { Data: 'Welcome!' },
        Body: { Text: { Data: 'Welcome to our service!' } }
      }
    });

    return await this.client.send(command);
  }
}
```

**Benefits:**
- Fails fast at startup (not in production)
- Region configurable per environment
- SES email verification checked at startup
- IAM permissions validated before accepting requests
- Same pattern works across all AWS accounts

---

## How the Exercise Works

### Step 1: You Get a Realistic AWS Scenario (2 min)

The skill presents you with actual AWS code that has config problems:

```
📦 SCENARIO: Welcome Email Feature (AWS SES)

CODE PROVIDED:
- src/handlers/signup.js (creates user in DynamoDB, sends email)
- src/services/email.js (calls AWS SES)
- src/db/users.js (DynamoDB operations)

AWS SERVICES USED:
- SES (Simple Email Service) - sending emails
- DynamoDB - user storage
- IAM - permissions

PROBLEMS TO FIND:
- Hardcoded AWS region
- No validation of SES source email
- Missing IAM role assumptions
- Config read in multiple places
- No verification that SES email is verified in AWS
```

### Step 2: The Skill Teaches You What "Good" Looks Like (3 min)

**The North Star** (quality bar for AWS):
- ✅ AWS region from config (not hardcoded)
- ✅ Validated at startup (fail-fast)
- ✅ SES source email verified in AWS Console
- ✅ IAM role/permissions validated
- ✅ Passed as explicit dependency (not ad-hoc SDK client creation)
- ✅ Timeout configuration explicit
- ✅ No hardcoded account IDs or ARNs

This is what you're aiming for.

### Step 3: The Skill Helps You Craft an AWS-Aware AI Prompt (5 min)

Instead of just "AI, fix this AWS config," the skill teaches you to prompt with AWS-specific constraints:

```
GOOD PROMPT (Generated by the skill):

Analyze this AWS SES email service code and create a Config Schema.

PROVIDED CODE:
- src/services/email.js (uses AWS SDK for SES)
- AWS services: SES, DynamoDB
- Deployment: multiple AWS accounts (dev, staging, prod)

OUTPUT SECTIONS REQUIRED:
1. Config Schema
   - AWS region (required, validated against valid regions)
   - SES source email (required, email format)
   - SES configuration set (optional)
   - Timeout settings
   - Account ID (for cross-account scenarios)

2. Validation Rules
   - What fails fast at startup?
   - What AWS validations to run? (SES email verified?)
   - Safe defaults vs required fields

3. Loading Strategy
   - Where to initialize AWS SDK clients?
   - How to pass config to services?
   - When to validate IAM permissions?

4. AWS-Specific Anti-Patterns Found
   - Hardcoded regions (cite line numbers)
   - Hardcoded account IDs or ARNs
   - Multiple SDK client instantiations
   - Missing IAM role validation
   - No SES verification check

CONSTRAINT: Do not guess.
- Cite specific code (file/line) for all claims
- Mark unknowns explicitly
- If suggesting AWS defaults, explain why they're safe
- Consider multi-account/multi-region deployment
```

**Why this matters:** AWS has specific failure modes (wrong region, unverified SES emails, IAM permission issues). You're learning to catch these proactively.

### Step 4: AI Responds, Skill Validates Against AWS North Star (5 min)

AI generates an AWS config schema. The skill automatically checks it:

```
⭐ NORTH STAR VALIDATION (AWS-Specific):

✅ Config schema has AWS region field
✅ Validation rules defined
✅ SES source email validation included
⚠️  Missing: SES verification check at startup
⚠️  Missing: IAM role assumption validation
❌ Anti-patterns section incomplete (hardcoded region not flagged)

SCORE: 6/10

💡 AWS-SPECIFIC IMPROVEMENTS NEEDED:

1. STARTUP VALIDATION MISSING:
   - Should verify SES source email is verified in AWS
   - Should validate IAM permissions before accepting traffic
   - Should fail fast if wrong region for SES email

2. HARDCODED VALUES NOT FLAGGED:
   - Region "us-east-1" hardcoded (line 4)
   - Source email not in config (line 7)

3. SDK CLIENT CREATION:
   - Multiple client instantiations (performance issue)
   - Should create once, reuse across requests
```

**You learn:** AWS configuration has layers (env vars, SDK defaults, IAM roles). AI needs to check ALL of them.

### Step 5: You Iterate to Improve (AWS-Focused) (5 min)

The skill suggests an AWS-specific follow-up prompt:

```
FOLLOW-UP PROMPT:

Improve the AWS configuration validation:

1. Add startup validation checks:
   - How to verify SES email is verified? (use DescribeIdentity)
   - How to validate IAM permissions? (test SES SendEmail)
   - Where should these checks run? (be specific)

2. Add AWS anti-patterns section:
   - Find hardcoded regions (cite line numbers)
   - Find hardcoded ARNs or account IDs
   - Find multiple SDK client creations
   - Explain the AWS-specific risk of each

3. Add multi-account considerations:
   - How to handle different SES emails per environment?
   - How to handle cross-account SES sending?
   - What about VPC endpoints vs public endpoints?
```

AI responds with AWS-aware improvements. New validation:

```
⭐ NORTH STAR VALIDATION (Round 2):

✅ Config schema complete (region, SES config, timeouts)
✅ Validation rules defined (fail-fast, AWS checks)
✅ SES verification check included (DescribeIdentity at startup)
✅ IAM permission validation (test send at startup)
✅ Anti-patterns identified with line numbers
✅ Multi-account deployment considerations

SCORE: 10/10 🎉

You've created an AWS North Star-aligned config schema!
```

### Step 6: You Get AWS-Ready Reusable Artifacts (2 min)

The skill generates AWS-specific templates you can use on real projects:

**Artifact 1: AWS Config Schema Template**
```yaml
aws_config_schema:
  aws:
    region:
      type: string
      required: true
      validation:
        - in: [us-east-1, us-east-2, us-west-1, us-west-2, eu-west-1, eu-central-1]
        - fail_fast: true
        - error: "AWS_REGION required and must be valid AWS region"

    account_id:
      type: string
      required: true
      format: "^[0-9]{12}$"
      validation:
        - fail_fast: true
        - error: "AWS_ACCOUNT_ID must be 12-digit account ID"

  ses:
    source_email:
      type: string
      required: true
      format: email
      validation:
        - fail_fast: true
        - runtime_check: verify_in_aws_ses
        - error: "SES_SOURCE_EMAIL must be verified in AWS SES Console"

    configuration_set_name:
      type: string
      required: false
      default: null
      validation:
        - runtime_check: verify_configuration_set_exists

    timeout_ms:
      type: integer
      required: false
      default: 10000
      range: [1000, 30000]
      reasoning: "10s reasonable for SES API calls"

  dynamodb:
    table_name:
      type: string
      required: true
      pattern: "^[a-zA-Z0-9_.-]+$"
      validation:
        - fail_fast: true
        - runtime_check: verify_table_exists

    endpoint:
      type: string
      required: false
      default: null  # uses AWS default
      purpose: "Override for local DynamoDB testing"
```

**Artifact 2: AWS Startup Validation Script**
```javascript
// src/config/aws-validation.js
const { SESClient, GetIdentityVerificationAttributesCommand } = require('@aws-sdk/client-ses');
const { DynamoDBClient, DescribeTableCommand } = require('@aws-sdk/client-dynamodb');

async function validateAwsConfiguration(config) {
  console.log('🔍 Validating AWS configuration...');

  // 1. Verify SES source email is verified in AWS
  const sesClient = new SESClient({ region: config.aws.region });

  try {
    const command = new GetIdentityVerificationAttributesCommand({
      Identities: [config.aws.ses.sourceEmail]
    });

    const response = await sesClient.send(command);
    const status = response.VerificationAttributes[config.aws.ses.sourceEmail]?.VerificationStatus;

    if (status !== 'Success') {
      throw new Error(
        `SES source email ${config.aws.ses.sourceEmail} is not verified in AWS. ` +
        `Status: ${status || 'NOT_FOUND'}. Please verify in SES Console.`
      );
    }

    console.log('✅ SES source email verified');
  } catch (error) {
    throw new Error(`SES validation failed: ${error.message}`);
  }

  // 2. Verify DynamoDB table exists
  const dynamoClient = new DynamoDBClient({ region: config.aws.region });

  try {
    const command = new DescribeTableCommand({
      TableName: config.aws.dynamodb.tableName
    });

    await dynamoClient.send(command);
    console.log('✅ DynamoDB table exists');
  } catch (error) {
    throw new Error(
      `DynamoDB table ${config.aws.dynamodb.tableName} not found in ` +
      `${config.aws.region}: ${error.message}`
    );
  }

  // 3. Test IAM permissions (send test email to verified address)
  try {
    const { SendEmailCommand } = require('@aws-sdk/client-ses');
    const testCommand = new SendEmailCommand({
      Source: config.aws.ses.sourceEmail,
      Destination: { ToAddresses: [config.aws.ses.sourceEmail] },
      Message: {
        Subject: { Data: '[STARTUP TEST] IAM Permission Check' },
        Body: { Text: { Data: 'This is a startup validation test. Safe to ignore.' } }
      }
    });

    await sesClient.send(testCommand);
    console.log('✅ IAM permissions valid (test email sent)');
  } catch (error) {
    throw new Error(
      `IAM permission check failed. Role may be missing ses:SendEmail: ${error.message}`
    );
  }

  console.log('✅ All AWS validations passed');
}

module.exports = { validateAwsConfiguration };
```

**Artifact 3: AWS Anti-Pattern Checklist**
```markdown
AWS CONFIG ANTI-PATTERNS TO AVOID:
□ Hardcoded AWS regions (breaks multi-region deployment)
□ Hardcoded account IDs or ARNs (breaks multi-account)
□ Multiple SDK client instantiations (performance, memory leak risk)
□ No SES email verification check (fails in prod if email not verified)
□ No IAM permission validation (silent failures if role wrong)
□ Reading AWS config inside request handlers (should be at startup)
□ Using SDK defaults without explicit configuration
□ Missing timeout configuration (hangs indefinitely)
□ Hardcoded DynamoDB table names (env-specific)
□ No cross-region/cross-account considerations

AWS-SPECIFIC VALIDATIONS TO ADD:
✓ Verify SES emails in AWS Console at startup
✓ Test IAM permissions before accepting traffic
✓ Validate region matches deployment region
✓ Check DynamoDB tables exist in correct region
✓ Verify VPC endpoints configured (if using private subnets)
✓ Validate KMS keys exist (if using encryption)
```

**Artifact 4: Environment-Specific Config Example**
```bash
# .env.dev
AWS_REGION=us-east-1
AWS_ACCOUNT_ID=123456789012
SES_SOURCE_EMAIL=dev-noreply@example.com
SES_CONFIG_SET=dev-email-tracking
DYNAMODB_TABLE_NAME=users-dev
SES_TIMEOUT_MS=10000

# .env.staging
AWS_REGION=us-west-2
AWS_ACCOUNT_ID=123456789012
SES_SOURCE_EMAIL=staging-noreply@example.com
SES_CONFIG_SET=staging-email-tracking
DYNAMODB_TABLE_NAME=users-staging
SES_TIMEOUT_MS=10000

# .env.prod
AWS_REGION=us-east-1
AWS_ACCOUNT_ID=987654321098
SES_SOURCE_EMAIL=noreply@example.com
SES_CONFIG_SET=prod-email-tracking
DYNAMODB_TABLE_NAME=users-prod
SES_TIMEOUT_MS=15000
```

---

## What You Actually Learn (AWS Edition)

### Immediate AWS Skills
1. How to validate AWS configuration at startup
2. How to check SES email verification programmatically
3. How to test IAM permissions before production traffic
4. How to structure multi-region/multi-account config
5. How to avoid common AWS SDK anti-patterns

### Deeper AWS Understanding
1. **Why region matters:** Hardcoded regions break multi-region deployment
2. **Why SES verification matters:** Unverified emails fail silently in prod
3. **Why IAM validation matters:** Wrong role = silent failures
4. **Why SDK client reuse matters:** Performance and connection pooling
5. **Why startup checks matter:** Catch AWS misconfig before traffic

### AWS-Specific Patterns You Can Reuse
- Config validation that checks actual AWS state (not just env vars)
- Startup health checks for AWS services
- Multi-account configuration patterns
- IAM permission testing strategies
- Region-aware configuration

---

## How This Fits Into AWS Best Practices

### AWS Well-Architected Framework Alignment

This exercise teaches patterns from AWS Well-Architected pillars:

**Operational Excellence:**
- ✅ Fail fast at startup (not in production)
- ✅ Validate configuration against actual AWS state
- ✅ Explicit configuration (no implicit SDK defaults)

**Security:**
- ✅ IAM permission validation
- ✅ No hardcoded credentials or account IDs
- ✅ Principle of least privilege (only required permissions)

**Reliability:**
- ✅ Multi-region configuration support
- ✅ Timeout configuration to prevent hangs
- ✅ Graceful degradation if SES unavailable

**Performance:**
- ✅ SDK client reuse (connection pooling)
- ✅ Explicit timeout configuration
- ✅ Avoid repeated AWS API calls for config

---

## Try It Yourself: AWS Quick Version

**If you want to practice this RIGHT NOW with AWS**, here's the minimal version:

### 1. Copy this AWS code (the "before" example)
```javascript
const { SESClient, SendEmailCommand } = require('@aws-sdk/client-ses');

async function sendWelcomeEmail(toEmail) {
  const client = new SESClient({ region: 'us-east-1' });
  const fromEmail = "noreply@example.com";

  const command = new SendEmailCommand({
    Source: fromEmail,
    Destination: { ToAddresses: [toEmail] },
    Message: {
      Subject: { Data: 'Welcome!' },
      Body: { Text: { Data: 'Welcome to our service!' } }
    }
  });

  try {
    await client.send(command);
    return true;
  } catch (error) {
    console.error(error);
    return false;
  }
}
```

### 2. Ask AI this AWS-specific prompt
```
Analyze this AWS SES email code and create a Config Schema & Validation Contract.

CODE:
[paste the code above]

AWS CONTEXT:
- Uses AWS SDK v3 (modular)
- Deploys to multiple AWS accounts (dev, staging, prod)
- Multiple regions (us-east-1, us-west-2)

OUTPUT (4 sections required):
1. Config Schema
   - AWS region (validated against valid regions)
   - SES source email (must be verified in SES)
   - Timeout configuration
   - Account ID for cross-account scenarios

2. Validation Rules
   - What fails fast at startup?
   - How to verify SES email is verified in AWS?
   - How to test IAM permissions?

3. Loading Strategy
   - Where to create SDK clients? (once at startup)
   - How to pass config to email service?
   - When to run AWS validations?

4. AWS Anti-Patterns Found
   - Hardcoded region (cite line number)
   - Hardcoded source email (cite line number)
   - SDK client created per-request (performance issue)
   - No SES verification check
   - No IAM permission validation

CONSTRAINT: Do not guess.
- Cite specific lines
- Mark unknowns
- Consider multi-account deployment
```

### 3. Check AI's output against these AWS criteria
- [ ] Did it identify AWS region hardcoding? (line 4)
- [ ] Did it suggest SES verification check at startup?
- [ ] Did it suggest IAM permission testing?
- [ ] Did it recommend SDK client reuse (not per-request)?
- [ ] Did it address multi-account/multi-region deployment?

### 4. If missing AWS-specific items, ask follow-up
```
Your output is missing AWS-specific validation:
1. How to verify SES email is verified in AWS? (use which API?)
2. How to test IAM permissions at startup?
3. Where should SDK clients be created? (startup vs per-request)

Please add these with code examples.
```

**That's it!** You've just done the AWS version of the exercise.

---

## AWS-Specific Questions This Exercise Answers

❓ "How do I validate SES email verification programmatically?"
→ Use GetIdentityVerificationAttributesCommand at startup

❓ "Should I create AWS SDK clients per-request or once?"
→ Once at startup (connection pooling, performance)

❓ "How do I test IAM permissions before production traffic?"
→ Send test email to verified address at startup

❓ "What if my app deploys to multiple AWS regions?"
→ Region from config, validate against allowed list

❓ "How do I handle different configs per AWS account?"
→ Environment-specific config files, validated at startup

❓ "What about cross-account SES sending?"
→ Add account ID to config, validate cross-account IAM role

---

## Real-World AWS Scenario

**Before this exercise:**
```
Developer: "It works in dev!"
[Deploys to staging]
❌ Fails silently - SES email not verified in staging account
[Hours of debugging]

Developer: "Fixed! Now it works in staging!"
[Deploys to prod in us-west-2]
❌ Fails - region hardcoded to us-east-1
[More hours of debugging]
```

**After this exercise:**
```
Developer: "Let me validate AWS config at startup"
[Runs validateAwsConfiguration()]
✅ Dev: All checks pass
✅ Staging: All checks pass
✅ Prod: All checks pass
[Deploys confidently]
```

---

**Bottom line:** This AWS-focused exercise teaches you to validate AWS configuration against **actual AWS state**, not just environment variables. You learn to catch region mismatches, unverified SES emails, and IAM permission issues **before production**, not after.

That's the AI Flower framework applied to AWS engineering.
