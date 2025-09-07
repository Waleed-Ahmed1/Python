# Break is used to break/Stop the loop (even the condtion is still true) like a button to break loop

i=1
while i < 6:
    print(i)
    if i == 3:
        print("I break in 3")
        break # Break the loop
    i += 1

# Continue means skip this iteration and goes next one 

nums = [12, -3, 0, 9, -8, 5]

for n in nums:
    if n < 0:
        continue  # Skip negative numbers
    print(n)


g = 1
while g <= 6:
    if g == 3:
        g += 1 # use this because when i ==3 so it continue and go to next iteration so i ==3 so again come this and continue becauase i+1 is below so that why use this
        continue # skip when i==3
    print(g)
    g += 1
