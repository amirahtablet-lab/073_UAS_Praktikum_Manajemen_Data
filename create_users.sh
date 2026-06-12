#!/bin/bash
INPUT_FILE="users.txt"

if [ ! -f "$INPUT_FILE" ]; then
echo "File $INPUT_FILE tidak ditemukan!"
exit 1
fi

while IFS= read -r username; do
if id "$username" &>/dev/null; then
echo "User $username sudah ada."
else

sudo useradd -m "$username"
echo "$username:$username@123" | sudo chpasswd
echo "User $username berhasil dibuat dengan password $username@123"
fi
done < "$INPUT_FILE"
