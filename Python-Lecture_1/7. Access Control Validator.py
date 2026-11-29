# 7. Access Control Validator
# Given is_active = True, is_verified = True, failed_attempts = 2, is_admin = False, is_blocked = False 
# A user can log in if they are active, verified, not blocked and have fewer than 3 failed attempts. 
# They can access the admin panel only if they can log in and are an admin. Print both results.

is_active = True
is_verified = True
failed_attempts = 2
is_blocked = False
is_admin = False

can_log_in = is_active and is_verified and not is_blocked and failed_attempts < 3

can_access_admin = can_log_in and is_admin

print("can_log_in :", can_log_in)
print("can_access_admin :", can_access_admin)






