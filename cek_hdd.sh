#!/bin/bash
SISA_SPACE=$(df -h / | awk 'NR==2 {print 100-int($5)}')
echo "Space hdd anda tinggal $SISA_SPACE%"
