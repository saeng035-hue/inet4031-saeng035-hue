
#!/usr/bin/env bash

set -uo pipefail

# Locate the capstone and repository directories.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CAPSTONE_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
REPO_DIR="$(cd "$CAPSTONE_DIR/.." && pwd)"

EVIDENCE_DIR="$CAPSTONE_DIR/evidence"
mkdir -p "$EVIDENCE_DIR"

EVIDENCE_FILE="$EVIDENCE_DIR/evidence-report.txt"

cd "$REPO_DIR" || exit 1

# Save terminal output to the evidence file.
exec > >(tee "$EVIDENCE_FILE") 2>&1

failures=0

run_check() {
    echo ""
    if "$@"; then
        echo "Command status: SUCCESS"
    else
        echo "Command status: FAILED"
        failures=$((failures + 1))
    fi
}

echo "========================================"
echo "Harborlight Logistics"
echo "Capstone Evidence Collection"
echo "Applied Data Science"
echo "========================================"

echo "Collection date: $(date -u)"
echo ""

echo "===== 1. GIT INFORMATION ====="

run_check git branch --show-current
run_check git log -1 --oneline

echo ""
echo "===== 2. KUBERNETES ENVIRONMENT ====="

run_check kubectl get nodes
run_check kubectl get deployments -A
run_check kubectl get pods -A

echo ""
echo "===== 3. APPLICATION HEALTH ====="

WEB_IP="$(kubectl get service web \
    -o jsonpath='{.spec.clusterIP}')"

if [ -n "$WEB_IP" ]; then
    run_check curl -fsS --max-time 15 \
        "http://$WEB_IP:8080/health"
else
    echo "FAILED: Web service not found."
    failures=$((failures + 1))
fi

echo ""
echo "===== 4. SECURITY CONTROLS ====="

run_check kubectl get networkpolicy -A

run_check kubectl get deployment web \
    -o 'jsonpath={.spec.template.spec.securityContext}{"\n"}{.spec.template.spec.containers[*].securityContext}{"\n"}'

run_check kubectl get deployment web db \
    -o 'jsonpath={range .items[*]}{.metadata.name}{" "}{.spec.template.spec.containers[*].resources}{"\n"}{end}'

echo ""
echo "===== 5. DATABASE AND BACKUP HEALTH ====="

run_check bash "$REPO_DIR/week-9/check.sh"

echo ""
echo "===== 6. PYTHON ENVIRONMENT ====="

PYTHON="$HOME/data-science-venv/bin/python"

run_check "$PYTHON" --version

run_check "$PYTHON" -c \
'import pandas, matplotlib, scipy; print("Required libraries imported successfully")'

echo ""
echo "===== 7. DATA SCIENCE PIPELINE ====="

run_check bash "$CAPSTONE_DIR/data-science/run_pipeline.sh"

echo ""
echo "===== 8. DATA QUALITY RESULTS ====="

run_check cat \
    "$CAPSTONE_DIR/data-science/output/data_quality.csv"

echo ""
echo "===== 9. STATISTICAL RESULTS ====="

run_check cat \
    "$CAPSTONE_DIR/data-science/output/statistical_check.txt"

echo ""
echo "===== 10. STAFFING ESTIMATE ====="

run_check cat \
    "$CAPSTONE_DIR/data-science/output/staffing_estimate.txt"

echo ""
echo "===== 11. GENERATED OUTPUT FILES ====="

run_check ls -lh "$CAPSTONE_DIR/data-science/output"

echo ""
echo "===== 12. DOCUMENTATION COUNTS ====="

echo "Control matrix entries:"
run_check grep -c '^| C[0-9]' \
    "$CAPSTONE_DIR/docs/control-matrix.md"

echo "Risk register entries:"
run_check grep -c '^| R[0-9].* | [0-9] |' \
    "$CAPSTONE_DIR/docs/risk-register.md"

echo ""
echo "========================================"
echo "EVIDENCE COLLECTION FINISHED"
echo "Failed commands: $failures"
echo "Evidence file: $EVIDENCE_FILE"
echo "========================================"

exit "$failures"
