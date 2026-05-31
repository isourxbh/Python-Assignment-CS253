# required classes

class PhysicsConstraintError(Exception):
    pass

class RollingStock:
    def __init__(self, id_str, weight):
        self.id_str = id_str
        self.weight = weight

class Locomotive(RollingStock):
    def __init__(self, id_str, weight, pull_capacity, fuel_rate):
        super().__init__(id_str, weight)
        self.pull_capacity = pull_capacity
        self.fuel_rate = fuel_rate

class FreightCar(RollingStock):
    def __init__(self, id_str, empty_weight, cargo_weight, destination):
        super().__init__(id_str, empty_weight)
        self.cargo_weight = cargo_weight
        self.destination = destination

    @property
    def total_weight(self):
        return self.weight + self.cargo_weight

class Train:
    def __init__(self):
        self.stock_list = []

    def couple(self, stock):
        self.stock_list.append(stock)

    def uncouple(self, stock_id):
        for i, s in enumerate(self.stock_list):
            if s.id_str == stock_id:
                return self.stock_list.pop(i)
        return None

    def get_total_weight(self):
        return sum(s.total_weight if isinstance(s, FreightCar) else s.weight for s in self.stock_list)

    def get_total_pull(self):
        return sum(s.pull_capacity for s in self.stock_list if isinstance(s, Locomotive))

    def validate_physics(self):
        if self.get_total_weight() > self.get_total_pull():
            raise PhysicsConstraintError(f"Train overloaded: weight {self.get_total_weight()} > pull {self.get_total_pull()}")

class RailwayNetwork:
    def __init__(self):
        self.links = {}

    def add_link(self, station_a, station_b, distance):
        self.links[(station_a, station_b)] = distance
        self.links[(station_b, station_a)] = distance

    def get_distance(self, station_a, station_b):
        return self.links.get((station_a, station_b), 0)

# function to run delivery schedule
def run_delivery_schedule(train, network, route_list):
    if not route_list:
        return 0.0

    total_fuel = 0.0
    # Processing each leg of the journey to calculate total fuel consumed
    for i in range(len(route_list) - 1):
        curr = route_list[i]
        nxt = route_list[i + 1]

        # Uncoupling freight cars that have reached their destination at the current station
        car_ids_to_remove = [s.id_str for s in train.stock_list if isinstance(s, FreightCar) and s.destination == curr]
        for cid in car_ids_to_remove:
            train.uncouple(cid)

        train.validate_physics()

        dist = network.get_distance(curr, nxt)
        weight = train.get_total_weight()
        
        locos = [s for s in train.stock_list if isinstance(s, Locomotive)]
        avg_rate = sum(l.fuel_rate for l in locos) / len(locos) if locos else 0.0

        total_fuel += weight * dist * avg_rate

    final_station = route_list[-1]
    for cid in [s.id_str for s in train.stock_list if isinstance(s, FreightCar) and s.destination == final_station]:
        train.uncouple(cid)

    return total_fuel

if __name__ == "__main__":
    net = RailwayNetwork()
    net.add_link("Delhi", "Kanpur", 400)
    net.add_link("Kanpur", "Prayagraj", 200)

    train = Train()
    train.couple(Locomotive("L1", 100, 500, 0.01))
    train.couple(FreightCar("C1", 20, 80, "Kanpur"))
    train.couple(FreightCar("C2", 20, 180, "Prayagraj"))

    print(run_delivery_schedule(train, net, ["Delhi", "Kanpur", "Prayagraj"]))
