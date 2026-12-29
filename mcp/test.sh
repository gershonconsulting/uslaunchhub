#!/bin/sh
# Smoke test: sh mcp/test.sh <server address>
U="$1"; q(){ curl -s -X POST "$U" -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' -d "$1"; echo; }
q '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18"}}'
curl -s -o /dev/null -w 'notification %{http_code}\n' -X POST "$U" -H 'content-type: application/json' -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'
q '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
for c in '"get_country_guide","arguments":{"country":"Deutschland"}' '"get_country_guide","arguments":{"country":"Atlantis"}' '"check_us_readiness","arguments":{"home_references":true,"named_buyer":false,"us_hours_person":true,"three_month_budget":true}' '"check_us_readiness","arguments":{}' '"plan_first_90_days","arguments":{"country":"Swiss","product":"lab instrument"}' '"find_guides","arguments":{"topic":"visa"}' '"list_launch_countries"' '"book_a_call"' '"nope"'; do q "{\"jsonrpc\":\"2.0\",\"id\":3,\"method\":\"tools/call\",\"params\":{\"name\":$c}}"; done
