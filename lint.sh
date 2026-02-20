#!/usr/bin/env bash
# Ruff Linting and Formatting Script
# Usage: ./lint.sh [check|fix|format|all]

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Ensure we're in the right directory
cd "$(dirname "$0")"

# Activate virtual environment if not already activated
if [[ -z "$VIRTUAL_ENV" ]]; then
    if [[ -f ".venv/bin/activate" ]]; then
        echo -e "${BLUE}Activating virtual environment...${NC}"
        source .venv/bin/activate
    else
        echo -e "${RED}Error: Virtual environment not found. Run 'uv venv' first.${NC}"
        exit 1
    fi
fi

# Check if ruff is installed
if ! command -v ruff &> /dev/null; then
    echo -e "${RED}Error: ruff is not installed. Run 'uv pip install ruff' first.${NC}"
    exit 1
fi

# Function to run ruff check
run_check() {
    echo -e "${BLUE}Running Ruff linter...${NC}"
    if ruff check app/ --statistics; then
        echo -e "${GREEN}✅ All checks passed!${NC}"
        return 0
    else
        echo -e "${YELLOW}⚠️  Linting issues found.${NC}"
        return 1
    fi
}

# Function to run ruff check with fix
run_fix() {
    echo -e "${BLUE}Running Ruff linter with auto-fix...${NC}"
    ruff check app/ --fix --statistics
    echo -e "${GREEN}✅ Auto-fix completed!${NC}"
}

# Function to run ruff format
run_format() {
    echo -e "${BLUE}Running Ruff formatter...${NC}"
    ruff format app/
    echo -e "${GREEN}✅ Formatting completed!${NC}"
}

# Main logic
case "${1:-all}" in
    check)
        run_check
        ;;
    fix)
        run_fix
        ;;
    format)
        run_format
        ;;
    all)
        echo -e "${BLUE}Running full linting and formatting suite...${NC}"
        echo ""
        run_fix
        echo ""
        run_format
        echo ""
        run_check
        echo ""
        echo -e "${GREEN}🎉 All done! Your code is clean and formatted.${NC}"
        ;;
    *)
        echo -e "${RED}Unknown command: $1${NC}"
        echo ""
        echo "Usage: $0 [check|fix|format|all]"
        echo ""
        echo "Commands:"
        echo "  check   - Run linter without making changes"
        echo "  fix     - Run linter with auto-fix"
        echo "  format  - Format code with Ruff"
        echo "  all     - Run fix, format, and check (default)"
        exit 1
        ;;
esac