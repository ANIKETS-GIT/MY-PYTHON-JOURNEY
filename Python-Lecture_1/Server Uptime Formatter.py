# Server Uptime Formatter
# A server has been running for total_seconds = 200000. 
# Convert it to days, hours, minutes and seconds (hint: use // and %). 
# Expected style: 2 days, 7 hours, 33 minutes, 20 seconds.

total_seconds = 200000
minute = 60
print(minute)
hour = 60*60
print(hour)
day = 24 * 3600
print(day)

days = total_seconds // day
remainder = total_seconds % day

hours = remainder // hour
remianders = remainder % hour

minutes = remianders // minute
remainderss = remianders % minute


print("days :",days,",", "hours :",hours,",", "minutes:",minutes,",", "seconds :",remainderss )
