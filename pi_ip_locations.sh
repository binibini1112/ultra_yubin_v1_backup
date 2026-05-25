#!/usr/bin/env bash
# Source this file when choosing the Raspberry Pi / ipTIME target IP by location.
#
# Usage examples:
#   source ./pi_ip_locations.sh
#   PI_IP="${PI_IP_220HO}" ./run_demo.sh
#   PI_IP="${PI_IP_SIHYEONJANG}" ./run_demo.sh

PI_IP_220HO="113.198.84.249"
PI_IP_SIHYEONJANG="223.194.146.28"

PI_SN_220HO="255.255.255.0"
PI_GW_220HO="113.198.84.254"
PI_DNS_220HO="113.198.74.100"
PI_DNS2_220HO="209.248.252.2"

PI_SN_SIHYEONJANG="255.255.255.0"
PI_GW_SIHYEONJANG="223.194.146.254"
PI_DNS_SIHYEONJANG="113.198.74.100"
PI_DNS2_SIHYEONJANG="203.248.252.2"
