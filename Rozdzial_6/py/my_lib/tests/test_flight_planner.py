import pytest

from ..controllers.flight_planner import FlightPlanner, FlightPoint

def test_loading_json():
    sut = FlightPlanner("my_lib/tests/ref/flight_plan_1.json")
    assert len(sut._db._landing_points) == 3
    assert len(sut._db._starting_points) == 3
    expected_landing_points_ = [FlightPoint(10,100,300),FlightPoint(10,50,300),FlightPoint(0,0,5)]
    expected_starting_points_ = [FlightPoint(10,100,300),FlightPoint(500,1000,300),FlightPoint(500,3000,300)]

    for i in range(len(expected_starting_points_)):
        assert FlightPoint.isEqual(expected_starting_points_[i], sut._db._starting_points[i])

    for i in range(len(expected_landing_points_)):
        assert FlightPoint.isEqual(expected_landing_points_[i], sut._db._landing_points[i])

def test_state_machine():
    sut = FlightPlanner("my_lib/tests/ref/flight_plan_1.json")
    assert len(sut._db._landing_points) == 3
    assert len(sut._db._starting_points) == 3
    expect_list = [FlightPoint(10,100,300),FlightPoint(500,1000,300),FlightPoint(500,3000,300),FlightPoint(10,100,300),FlightPoint(10,50,300),FlightPoint(0,0,5)]
    for item in expect_list:
        print(item)
        point = sut.GetNewPoint()
        
        assert FlightPoint.isEqual(point,item)
    assert FlightPoint.isEqual(expect_list[-1],sut.GetNewPoint())