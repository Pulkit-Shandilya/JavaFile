class Maths {
    int add(int a, int b) {
        return a + b;
    }

    double add(double a, double b) {
        return a + b;
    }

    int add(int a, int b, int c) {
        return a + b + c;
    }
}

public class OverloadingDemo {
    public static void main(String[] args) {
        Maths m = new Maths();
        System.out.println("add(int, int) = " + m.add(10, 20));
        System.out.println("add(double, double) = " + m.add(2.5, 3.5));
        System.out.println("add(int, int, int) = " + m.add(1, 2, 3));
    }
}
