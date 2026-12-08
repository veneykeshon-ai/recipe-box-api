from auth_utils import hash_password, verify_password

password = "Secret123!"  # temporary test password

hash_value = hash_password(password)
print("HASH:", hash_value)

print("Correct password check:", verify_password(hash_value, "Secret123!"))
print("Wrong  password check:", verify_password(hash_value, "Wrong123!"))
