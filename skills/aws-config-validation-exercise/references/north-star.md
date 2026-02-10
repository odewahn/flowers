# North Star Quality Criteria

## What "Good" Looks Like

Use these criteria to validate AI-generated config schemas. Each criterion is worth 1 point (10 total).

## 1. Config Schema Structure (2 points)

**Excellent (2/2):**
- Uses TypedDict for type-safe config structure
- All fields defined with proper types (str, int, Optional[str])
- Clear naming conventions
- Includes AWS region, SES config, DynamoDB config

**Partial (1/2):**
- Uses Dict[str, Any] but has clear structure
- Missing some type hints
- Structure is present but not type-safe

**Poor (0/2):**
- No clear structure
- Just dict with no typing
- Missing key config sections

## 2. Validation Rules (2 points)

**Excellent (2/2):**
- Fail-fast validation at startup (raise ValueError)
- Validates required fields
- Validates formats (email regex, region list, account ID format)
- Validates ranges (timeout values)
- Clear error messages

**Partial (1/2):**
- Some validation present
- Missing format checks or range checks
- Error messages not specific

**Poor (0/2):**
- No validation
- Validation happens too late (at runtime)
- Silent failures

## 3. AWS-Specific Validation (2 points)

**Excellent (2/2):**
- SES email verification check using boto3 (`get_identity_verification_attributes`)
- IAM permission testing (test send at startup)
- DynamoDB table existence check
- Specific error handling for AWS error codes

**Partial (1/2):**
- Mentions AWS validation but no code examples
- Generic AWS checks without specific APIs

**Poor (0/2):**
- No AWS-specific validation
- Only validates environment variables

## 4. boto3 Client Management (1 point)

**Excellent (1/1):**
- Clients created once at startup (factory pattern)
- Session vs client distinction clear
- Timeout configuration shown
- Reuse pattern demonstrated

**Poor (0/1):**
- Clients created per-request
- No guidance on reuse
- No timeout configuration

## 5. Type Safety (Python) (1 point)

**Excellent (1/1):**
- TypedDict used for config structure
- Type hints on all functions (return types, parameters)
- Proper imports from typing module

**Poor (0/1):**
- No type hints
- Using dict without TypedDict
- Missing function annotations

## 6. Exception Handling (1 point)

**Excellent (1/1):**
- Catches `botocore.exceptions.ClientError` specifically
- Checks error codes (AccessDenied, MessageRejected, etc.)
- Uses logging module (not print())
- Re-raises appropriately

**Poor (0/1):**
- Catches generic Exception
- Uses print() instead of logging
- No error code checking

## 7. Loading Strategy (1 point)

**Excellent (1/1):**
- Config loaded once at startup
- Passed as explicit dependency (dependency injection)
- Clear separation: load → validate → use
- Specific file/function names provided

**Poor (0/1):**
- Vague ("load at startup")
- No specific location
- Ad-hoc reads throughout code

## 8. Anti-Patterns Identified (1 point)

**Excellent (1/1):**
- Lists anti-patterns with line numbers
- Explains the risk of each
- Covers: hardcoded regions, boto3 client per-request, print(), Exception catching
- Cites specific code

**Poor (0/1):**
- Generic anti-patterns without specifics
- No line numbers
- Doesn't cite the provided code

## Scoring Guide

- **10/10**: Perfect - meets all criteria
- **8-9/10**: Excellent - minor improvements needed
- **6-7/10**: Good - needs iteration on 2-3 areas
- **4-5/10**: Acceptable - significant gaps, needs multiple iterations
- **0-3/10**: Poor - start over with better prompt

## Common Gaps to Check For

When validating AI output, specifically look for:

1. **Missing TypedDict** - Should use TypedDict, not just Dict[str, Any]
2. **No AWS runtime checks** - Should actually call boto3 APIs to verify SES
3. **boto3 client per-request** - Should create once and reuse
4. **Using print()** - Should use logging module
5. **Generic Exception** - Should catch ClientError specifically
6. **Vague loading strategy** - Should name specific files/functions
7. **No line numbers in anti-patterns** - Should cite specific lines
8. **No timeout config** - Should configure boto3 timeouts
9. **No error code handling** - Should check specific AWS error codes
10. **No multi-account/multi-region consideration** - Should address this

## Iteration Guidance

If score < 8/10, suggest specific follow-up prompts:

**Missing type hints (Score 6-7):**
```
Add type safety:
- Define TypedDict for config structure
- Add type hints to all functions
- Show proper imports from typing module
```

**Missing AWS checks (Score 5-6):**
```
Add AWS validation at startup:
- Show how to verify SES email using boto3
- Show how to test IAM permissions
- Show how to check DynamoDB table exists
Use specific boto3 API calls with code examples.
```

**Missing boto3 patterns (Score 6-7):**
```
Improve boto3 client management:
- Show factory pattern for creating clients once
- Explain session vs client
- Add timeout configuration
Provide Python code example.
```
