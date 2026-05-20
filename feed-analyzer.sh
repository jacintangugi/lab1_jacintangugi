#!/bin/bash
# feed-analyzer.sh
# Finds the Top 5 Most Active Twitter Users

echo "========================================"
echo "  TOP 5 MOST ACTIVE TWITTER USERS"
echo "========================================"
echo ""

tail -n +2 twitter_data.csv \
    | cut -d',' -f2 \
    | sort \
    | uniq -c \
    | sort -rn \
    | head -5 \
    | awk '{printf "  %d. %s - %d tweets\n", NR, $2, $1}'

echo ""
echo "========================================"
echo "  Done!"
echo "========================================"