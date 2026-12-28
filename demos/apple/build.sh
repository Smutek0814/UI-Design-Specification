#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
xcodegen generate
mkdir -p build
if [[ ${1:-device} == device ]]; then
  xcodebuild -project Ledger.xcodeproj -scheme Ledger -configuration Release \
    -destination generic/platform=iOS -derivedDataPath build CODE_SIGNING_ALLOWED=NO build
  cd build
  mkdir -p Payload
  ditto Build/Products/Release-iphoneos/Ledger.app Payload/Ledger.app
  lipo Payload/Ledger.app/Ledger -verify_arch arm64
  plutil -lint Payload/Ledger.app/Info.plist
  ditto -c -k --keepParent Payload Ledger.ipa
  exit
fi
device=$(xcrun simctl list devices available -j | python3 -c '
import json,sys
phones=[d for r,ds in json.load(sys.stdin)["devices"].items() if "iOS" in r for d in ds if d["name"].startswith("iPhone")]
print(next((d for d in phones if d["name"]=="iPhone 16"),phones[0])["udid"])')
xcrun simctl bootstatus "$device" -b
args=(-project Ledger.xcodeproj -scheme Ledger -destination "id=$device" -derivedDataPath build -parallel-testing-enabled NO)
xcodebuild "${args[@]}" build-for-testing
xcrun simctl io "$device" recordVideo --codec=h264 --force build/ledger.mp4 &
recorder=$!
trap 'kill -INT "$recorder" || true; wait "$recorder" || true' EXIT
xcodebuild "${args[@]}" test-without-building
xcrun simctl io "$device" screenshot build/ledger.png
