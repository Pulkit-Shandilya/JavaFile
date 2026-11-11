class Student {
    String name;
    int roll;

    Student() {
        name = "Unknown";
        roll = 0;
        System.out.println("Default constructor called");
    }

    Student(String name, int roll) {
        this.name = name;
        this.roll = roll;
        System.out.println("Parameterized constructor called");
    }

    Student(Student other) {
        this.name = other.name;
        this.roll = other.roll;
        System.out.println("Copy constructor called");
    }

    void display() {
        System.out.println("Name = " + name + ", Roll = " + roll);
    }
}

public class ConstructorDemo {
    public static void main(String[] args) {
        Student s1 = new Student();
        s1.display();
        Student s2 = new Student("Aman", 101);
        s2.display();
        Student s3 = new Student(s2);
        s3.display();
    }
}
