class Vehicle {
    void run() {
        System.out.println("Vehicle is running");
    }
}

class Bike extends Vehicle {
    void run() {
        System.out.println("Bike is running");
    }
}

public class OverridingDemo {
    public static void main(String[] args) {
        Vehicle v = new Vehicle();
        v.run();
        Vehicle b = new Bike();
        b.run();
    }
}
