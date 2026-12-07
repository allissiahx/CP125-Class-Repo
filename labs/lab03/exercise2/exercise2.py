# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations, station_name):
    if station_name in stations:
        return stations.index(station_name)
    return -1


def count_stops (station_list, starting_station, ending_station):
    starting_station = find_station(station_list, station_name)
    ending_station = find_station(station_list, station_name)
    return ending_station - starting_station