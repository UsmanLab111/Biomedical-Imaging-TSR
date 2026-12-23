# 6. Verify required dataset files and sizes

echo "Checking required dataset files..."

declare -A EXPECTED_SIZES=(
    ["temp4envi"]=1680384000
    ["temp4envi.hdr"]=244
)

for FILE in temp4envi temp4envi.hdr; do

    FILE_PATH="${EXTRACT_DIR}/${FILE}"

    if [[ ! -s "${FILE_PATH}" ]]; then
        echo "ERROR: Missing or empty file: ${FILE}"
        exit 1
    fi

    ACTUAL_SIZE=$(stat -c%s "${FILE_PATH}")
    EXPECTED_SIZE="${EXPECTED_SIZES[$FILE]}"

    if [[ "${ACTUAL_SIZE}" -ne "${EXPECTED_SIZE}" ]]; then
        echo "ERROR: Unexpected file size for ${FILE}"
        echo "Expected: ${EXPECTED_SIZE} bytes"
        echo "Actual: ${ACTUAL_SIZE} bytes"
        exit 1
    fi

    echo "Verified: ${FILE} (${ACTUAL_SIZE} bytes)"

done

# Check optional original thermal camera file

if [[ -s "${EXTRACT_DIR}/1211_1.MIR" ]]; then
    echo "Found original thermal camera file: 1211_1.MIR"
else
    echo "NOTE: Original MIR file is not included."
    echo "ENVI-based thermal image analysis can proceed."
fi