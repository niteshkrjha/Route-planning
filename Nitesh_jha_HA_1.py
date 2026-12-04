#Route planning challenge
# 1) getting user input about trip
route_name = input("enter the route name : ")
travel_time_min = float(input("enter the travel time : "))
average_travel_speed = float (input("enter the average travel speed in mph : "))

# 2) travel time conversion from minutes to hours
travel_time_hours = (travel_time_min / 60)

# 3) calculate the estimated distance
estimated_distance = travel_time_hours * average_travel_speed

# 4) calculate an additional trip measure
# how many miles  travelled every 15 mins
distance_per_15_min = average_travel_speed *(15/60)

# 5) Display trip summary
print()
print("Trip forecast")
print()
print("Route :   ", route_name )
print("Travel Time :  " , travel_time_min , "minutes")
print("Average Speed :   ", average_travel_speed , "mph")
print("Estimated Distance :   ", estimated_distance , "miles")
print("Distance per 15 minutes :   ", distance_per_15_min , "miles")






