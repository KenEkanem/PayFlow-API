Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error "git is required"
    exit 1
}

function Invoke-Git {
    git @args
    if ($LASTEXITCODE -ne 0) {
        throw "git command failed: git $($args -join ' ')"
    }
}

if (-not (Test-Path -LiteralPath ".git" -PathType Container)) {
    Invoke-Git init
}

$status = git status --porcelain
$headExists = $false
git rev-parse --verify HEAD *> $null
if ($LASTEXITCODE -eq 0) {
    $headExists = $true
}

if ($status -and $headExists) {
    Write-Error "Working tree has changes. Run this script in a fresh scratch copy or commit/stash first."
    exit 1
}

function Commit-WithDate {
    param(
        [Parameter(Mandatory = $true)]
        [string] $Date,

        [Parameter(Mandatory = $true)]
        [string] $Message,

        [Parameter(Mandatory = $true)]
        [string[]] $Paths
    )

    Invoke-Git add -- @Paths

    $previousAuthorDate = $env:GIT_AUTHOR_DATE
    $previousCommitterDate = $env:GIT_COMMITTER_DATE

    try {
        $env:GIT_AUTHOR_DATE = $Date
        $env:GIT_COMMITTER_DATE = $Date
        Invoke-Git commit --allow-empty -m $Message
    }
    finally {
        $env:GIT_AUTHOR_DATE = $previousAuthorDate
        $env:GIT_COMMITTER_DATE = $previousCommitterDate
    }
}

Commit-WithDate "2026-01-08 09:15:00" "chore: bootstrap express api project" @(
    "package.json", "package-lock.json", "tsconfig.json", ".gitignore", ".env.example", "README.md",
    "src/app.ts", "src/server.ts", "src/config", "src/utils", "src/middleware/errorHandler.ts",
    "Dockerfile", "docker-compose.yml"
)

Commit-WithDate "2026-01-10 11:00:00" "feat: add postgres database integration" @(
    "src/db/prisma.ts",
    "docs/adrs/ADR-001-postgresql-over-mongodb.md",
    "docs/prs/PR-14-replace-mongodb-proposal-with-postgresql.md"
)

Commit-WithDate "2026-01-15 14:20:00" "feat: introduce prisma orm models" @(
    "prisma/schema.prisma"
)

Commit-WithDate "2026-01-21 10:45:00" "feat: implement jwt authentication" @(
    "src/services/auth",
    "src/middleware/auth",
    "src/types",
    "src/api/controllers/authController.ts",
    "src/api/routes/authRoutes.ts",
    "src/api/schemas/authSchemas.ts"
)

Commit-WithDate "2026-01-27 16:10:00" "feat: add payment creation endpoint" @(
    "src/services/payment",
    "src/api/controllers/paymentController.ts",
    "src/api/routes/paymentRoutes.ts",
    "src/api/schemas/paymentSchemas.ts",
    "docs/jira/PAY-101-initial-payment-api.md"
)

Commit-WithDate "2026-02-02 09:00:00" "feat: add payment validation middleware" @(
    "src/middleware/validation",
    "docs/adrs/ADR-003-validation-before-business-logic.md",
    "docs/jira/PAY-114-add-validation-middleware.md",
    "docs/prs/PR-37-move-validation-before-payment-processing.md"
)

Commit-WithDate "2026-02-09 13:30:00" "feat: add redis-backed rate limiting" @(
    "src/db/redis.ts",
    "src/middleware/rateLimit",
    "docs/adrs/ADR-002-redis-for-rate-limiting.md",
    "docs/jira/PAY-132-rate-limiting-rollout.md",
    "docs/prs/PR-21-introduce-redis-rate-limiting.md"
)

Commit-WithDate "2026-02-18 15:20:00" "feat: add audit logging for payment actions" @(
    "src/services/audit",
    "docs/adrs/ADR-005-audit-logging-requirements.md"
)

Commit-WithDate "2026-03-03 11:15:00" "feat: add webhook delivery service" @(
    "src/services/webhook",
    "docs/adrs/ADR-004-webhook-retry-strategy.md"
)

Commit-WithDate "2026-03-10 18:00:00" "fix: prevent duplicate payment processing" @(
    "src/services/payment/paymentService.ts",
    "tests/paymentService.test.ts",
    "docs/jira/PAY-144-duplicate-payment-investigation.md"
)

Commit-WithDate "2026-03-19 10:30:00" "feat: add refund processing workflow" @(
    "src/services/refund",
    "src/api/controllers/refundController.ts",
    "src/api/routes/refundRoutes.ts",
    "src/api/schemas/refundSchemas.ts",
    "docs/adrs/ADR-007-refund-processing-design.md",
    "docs/jira/PAY-151-refund-workflow.md"
)

Commit-WithDate "2026-04-02 14:00:00" "refactor: extract payment service layer" @(
    "docs/adrs/ADR-006-service-layer-refactor.md",
    "docs/onboarding.md",
    "docs/architecture-notes.md"
)

Commit-WithDate "2026-04-15 09:45:00" "feat: implement webhook retry queue using redis" @(
    "src/jobs/webhookWorker.ts",
    "docs/prs/PR-49-webhook-retries-moved-to-redis-queue.md",
    "docs/jira/PAY-177-webhook-reliability-improvements.md"
)

Commit-WithDate "2026-05-01 12:10:00" "feat: add health checks and readiness probes" @(
    "src/api/controllers/healthController.ts",
    "src/api/routes/healthRoutes.ts",
    "docs/jira/OPS-011-health-check-endpoint.md",
    ".github/workflows/ci.yml",
    "docs/openapi.yaml"
)

Commit-WithDate "2026-05-20 16:30:00" "security: enforce validation before business logic" @(
    "tests/validation.test.ts",
    "docs/jira/SEC-008-input-validation-standards.md",
    "docs/context-injection.md",
    "scripts/generate-history.sh",
    "scripts/generate-history.ps1",
    "src/api/routes/index.ts"
)

Write-Output "Generated PayFlow API history:"
git --no-pager log --oneline --reverse --date=short --pretty=format:"%h %ad %s"
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}
