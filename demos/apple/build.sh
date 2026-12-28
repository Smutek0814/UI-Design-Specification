#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
xcodegen generate
target=${1:-FieldNotes}
case "$target" in
  FieldNotes) destination='generic/platform=iOS'; sdk=iphoneos ;;
  FieldNotesMac) destination='platform=macOS'; sdk=macosx ;;
  *) exit 2 ;;
esac
xcodebuild -project FieldNotes.xcodeproj -scheme "$target" -destination "$destination" \
  -configuration Release -derivedDataPath build CODE_SIGNING_ALLOWED=NO build
cd build
if [[ "$target" == FieldNotes ]]; then
  mkdir -p Payload
  ditto Build/Products/Release-iphoneos/FieldNotes.app Payload/FieldNotes.app
  test -x Payload/FieldNotes.app/FieldNotes
  test "$(find Payload/FieldNotes.app/photos -name '*.webp' | wc -l)" -eq 9
  lipo -verify_arch arm64 Payload/FieldNotes.app/FieldNotes
  plutil -lint Payload/FieldNotes.app/Info.plist
  ditto -c -k --keepParent Payload FieldNotes.ipa
else
  codesign --force --deep --sign - Build/Products/Release/FieldNotesMac.app
  ditto -c -k --keepParent Build/Products/Release/FieldNotesMac.app FieldNotesMac.zip
fi
