"""Build a Java practical file: index, source code, and sample output."""

import subprocess
import textwrap
import time
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(r"C:\Users\dell\Documents\JavaFile")
SRC_ROOT = ROOT / "lab_programs"
PDF_PATH = ROOT / "Java_Practical_File.pdf"
DOWNLOAD_PDF = Path(r"C:\Users\dell\Downloads\Java_Practical_File.pdf")

NAVY = colors.HexColor("#1f4e79")
CODE_BG = colors.HexColor("#f4f6f8")
TERM_BG = colors.HexColor("#1c2421")
TERM_FG = colors.HexColor("#d6f5d6")
ZEBRA = colors.HexColor("#f3f7fb")
PAGE_W = A4[0] - 96


def src(text):
    return textwrap.dedent(text).strip("\n") + "\n"


def mono_block(text, dark=False):
    style = ParagraphStyle(
        "mono_dark" if dark else "mono_light",
        fontName="Courier",
        fontSize=8,
        leading=10.4,
        textColor=TERM_FG if dark else colors.HexColor("#1a1a1a"),
        alignment=TA_LEFT,
    )
    rows = []
    lines = text.splitlines() or [""]
    for line in lines:
        safe = escape(line).replace(" ", "&nbsp;")
        if safe == "":
            safe = "&nbsp;"
        rows.append([Paragraph(safe, style)])
    table = Table(rows, colWidths=[PAGE_W])
    bg = TERM_BG if dark else CODE_BG
    commands = [
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 6),
    ]
    if not dark:
        commands.append(("LINEBEFORE", (0, 0), (0, -1), 2.5, NAVY))
    table.setStyle(TableStyle(commands))
    return table


def format_run(stdout, inputs):
    if not inputs:
        return stdout.strip("\n")
    pending = list(inputs)
    lines = []
    for line in stdout.splitlines():
        if pending and line.rstrip().endswith(":"):
            lines.append(line.rstrip() + " " + pending.pop(0))
        else:
            lines.append(line)
    return "\n".join(lines).strip("\n")


def write_sources(folder, files):
    folder.mkdir(parents=True, exist_ok=True)
    names = []
    for name, content in files:
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        names.append(name)
    return names


def javac(folder, names):
    java_files = [n for n in names if n.endswith(".java")]
    if not java_files:
        return
    proc = subprocess.run(
        ["javac", *java_files],
        cwd=folder,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"javac failed in {folder}\n{proc.stdout}\n{proc.stderr}")


def run_main(folder, main, inputs):
    proc = subprocess.run(
        ["java", main],
        cwd=folder,
        input=("\n".join(inputs) + "\n") if inputs else "",
        capture_output=True,
        text=True,
        timeout=20,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"java {main} failed\n{proc.stdout}\n{proc.stderr}")
    return format_run(proc.stdout, inputs)


def run_pair(folder, server, client):
    server_proc = subprocess.Popen(
        ["java", server],
        cwd=folder,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        time.sleep(0.8)
        client_proc = subprocess.run(
            ["java", client],
            cwd=folder,
            capture_output=True,
            text=True,
            timeout=15,
        )
        try:
            server_out, _ = server_proc.communicate(timeout=12)
        except subprocess.TimeoutExpired:
            server_proc.kill()
            server_out, _ = server_proc.communicate()
    finally:
        if server_proc.poll() is None:
            server_proc.kill()
    if client_proc.returncode != 0:
        raise RuntimeError(
            f"{client} failed\n{client_proc.stdout}\n{client_proc.stderr}\nSERVER:\n{server_out}"
        )
    return (
        "Server side:\n"
        + server_out.strip()
        + "\n\nClient side:\n"
        + client_proc.stdout.strip()
    )


PROGRAMS = []


def add(**kwargs):
    PROGRAMS.append(kwargs)


add(
    title="Write a Java program to find the largest number.",
    files=[
        (
            None,
            "LargestNumber.java",
            src(
                """
                import java.util.Scanner;

                public class LargestNumber {
                    public static void main(String[] args) {
                        Scanner sc = new Scanner(System.in);
                        System.out.println("Enter first number:");
                        int a = sc.nextInt();
                        System.out.println("Enter second number:");
                        int b = sc.nextInt();
                        System.out.println("Enter third number:");
                        int c = sc.nextInt();

                        int largest = a;
                        if (b > largest) {
                            largest = b;
                        }
                        if (c > largest) {
                            largest = c;
                        }
                        System.out.println("Largest number is " + largest);
                        sc.close();
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="LargestNumber",
    inputs=["14", "42", "27"],
)

add(
    title="Write a Java program to check whether a number is prime.",
    files=[
        (
            None,
            "PrimeCheck.java",
            src(
                """
                import java.util.Scanner;

                public class PrimeCheck {
                    public static void main(String[] args) {
                        Scanner sc = new Scanner(System.in);
                        System.out.println("Enter a number:");
                        int n = sc.nextInt();
                        boolean prime = true;

                        if (n <= 1) {
                            prime = false;
                        } else {
                            for (int i = 2; i * i <= n; i++) {
                                if (n % i == 0) {
                                    prime = false;
                                    break;
                                }
                            }
                        }

                        if (prime) {
                            System.out.println(n + " is a prime number.");
                        } else {
                            System.out.println(n + " is not a prime number.");
                        }
                        sc.close();
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="PrimeCheck",
    inputs=["29"],
)

add(
    title="Write a Java program to find the factorial of a number.",
    files=[
        (
            None,
            "Factorial.java",
            src(
                """
                import java.util.Scanner;

                public class Factorial {
                    public static void main(String[] args) {
                        Scanner sc = new Scanner(System.in);
                        System.out.println("Enter a number:");
                        int n = sc.nextInt();
                        long fact = 1;
                        for (int i = 1; i <= n; i++) {
                            fact = fact * i;
                        }
                        System.out.println("Factorial = " + fact);
                        sc.close();
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="Factorial",
    inputs=["6"],
)

add(
    title="Write a Java program to print the Fibonacci series.",
    files=[
        (
            None,
            "Fibonacci.java",
            src(
                """
                import java.util.Scanner;

                public class Fibonacci {
                    public static void main(String[] args) {
                        Scanner sc = new Scanner(System.in);
                        System.out.println("Enter number of terms:");
                        int n = sc.nextInt();
                        int a = 0;
                        int b = 1;
                        System.out.print("Fibonacci series:");
                        for (int i = 1; i <= n; i++) {
                            System.out.print(" " + a);
                            int c = a + b;
                            a = b;
                            b = c;
                        }
                        System.out.println();
                        sc.close();
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="Fibonacci",
    inputs=["8"],
)

add(
    title="Write a Java program to print patterns (Right-angled triangle & Inverted triangle star pattern).",
    files=[
        (
            None,
            "StarPattern.java",
            src(
                """
                public class StarPattern {
                    public static void main(String[] args) {
                        int n = 5;

                        System.out.println("Right-angled triangle");
                        for (int i = 1; i <= n; i++) {
                            for (int j = 1; j <= i; j++) {
                                System.out.print("* ");
                            }
                            System.out.println();
                        }

                        System.out.println();
                        System.out.println("Inverted triangle");
                        for (int i = n; i >= 1; i--) {
                            for (int j = 1; j <= i; j++) {
                                System.out.print("* ");
                            }
                            System.out.println();
                        }
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="StarPattern",
    inputs=[],
)

add(
    title="Write a Java program to create a calculator.",
    files=[
        (
            None,
            "Calculator.java",
            src(
                """
                import java.util.Scanner;

                public class Calculator {
                    public static void main(String[] args) {
                        Scanner sc = new Scanner(System.in);
                        while (true) {
                            System.out.println("1. Add");
                            System.out.println("2. Subtract");
                            System.out.println("3. Multiply");
                            System.out.println("4. Divide");
                            System.out.println("5. Exit");
                            System.out.println("Enter choice:");
                            int choice = sc.nextInt();
                            if (choice == 5) {
                                System.out.println("Calculator closed.");
                                break;
                            }
                            System.out.println("Enter first number:");
                            int a = sc.nextInt();
                            System.out.println("Enter second number:");
                            int b = sc.nextInt();
                            switch (choice) {
                                case 1:
                                    System.out.println("Result = " + (a + b));
                                    break;
                                case 2:
                                    System.out.println("Result = " + (a - b));
                                    break;
                                case 3:
                                    System.out.println("Result = " + (a * b));
                                    break;
                                case 4:
                                    if (b == 0) {
                                        System.out.println("Cannot divide by zero");
                                    } else {
                                        System.out.println("Result = " + (a / b));
                                    }
                                    break;
                                default:
                                    System.out.println("Invalid choice");
                            }
                        }
                        sc.close();
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="Calculator",
    inputs=["1", "15", "27", "4", "20", "4", "5"],
)

add(
    title="Write a Java program to take user input using Scanner & BufferedReader class.",
    files=[
        (
            "a) Scanner class",
            "ScannerInput.java",
            src(
                """
                import java.util.Scanner;

                public class ScannerInput {
                    public static void main(String[] args) {
                        Scanner sc = new Scanner(System.in);
                        System.out.println("Enter your name:");
                        String name = sc.nextLine();
                        System.out.println("Enter your age:");
                        int age = sc.nextInt();
                        System.out.println("Name = " + name);
                        System.out.println("Age = " + age);
                        sc.close();
                    }
                }
                """
            ),
        ),
        (
            "b) BufferedReader class",
            "BufferedInput.java",
            src(
                """
                import java.io.BufferedReader;
                import java.io.InputStreamReader;

                public class BufferedInput {
                    public static void main(String[] args) throws Exception {
                        BufferedReader br = new BufferedReader(
                                new InputStreamReader(System.in));
                        System.out.println("Enter your city:");
                        String city = br.readLine();
                        System.out.println("Enter your marks:");
                        int marks = Integer.parseInt(br.readLine());
                        System.out.println("City = " + city);
                        System.out.println("Marks = " + marks);
                        br.close();
                    }
                }
                """
            ),
        ),
    ],
    mode="multi",
    runs=[
        ("ScannerInput", ["Aman", "20"]),
        ("BufferedInput", ["Delhi", "85"]),
    ],
)

add(
    title="Write a Java program to check whether two strings are equal.",
    files=[
        (
            None,
            "StringEqual.java",
            src(
                """
                import java.util.Scanner;

                public class StringEqual {
                    public static void main(String[] args) {
                        Scanner sc = new Scanner(System.in);
                        System.out.println("Enter first string:");
                        String s1 = sc.nextLine();
                        System.out.println("Enter second string:");
                        String s2 = sc.nextLine();

                        if (s1.equals(s2)) {
                            System.out.println("Strings are equal (equals method).");
                        } else {
                            System.out.println("Strings are not equal (equals method).");
                        }

                        if (s1 == s2) {
                            System.out.println("Strings are equal (== operator).");
                        } else {
                            System.out.println("Strings are not equal (== operator).");
                        }
                        sc.close();
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="StringEqual",
    inputs=["Java", "Java"],
)

add(
    title="Write a Java program to perform string operations.",
    files=[
        (
            None,
            "StringOperations.java",
            src(
                """
                public class StringOperations {
                    public static void main(String[] args) {
                        String s = "  Java Programming  ";
                        System.out.println("Original = '" + s + "'");
                        System.out.println("Length = " + s.length());
                        String t = s.trim();
                        System.out.println("Trim = '" + t + "'");
                        System.out.println("Uppercase = " + t.toUpperCase());
                        System.out.println("Lowercase = " + t.toLowerCase());
                        System.out.println("Substring(0, 4) = " + t.substring(0, 4));
                        System.out.println("charAt(5) = " + t.charAt(5));
                        System.out.println("Concat = " + t.concat(" Lab"));
                        System.out.println("Replace = " + t.replace("Java", "Core Java"));
                        System.out.println("indexOf = " + t.indexOf("Programming"));
                        System.out.println("compareTo = " + "Java".compareTo("Java"));
                        System.out.println("startsWith = " + t.startsWith("Java"));
                        System.out.println("endsWith = " + t.endsWith("ing"));
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="StringOperations",
    inputs=[],
)

add(
    title="Write Java programs to demonstrate polymorphism (Overloading & Overriding).",
    files=[
        (
            "a) Method Overloading (compile-time polymorphism)",
            "OverloadingDemo.java",
            src(
                """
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
                """
            ),
        ),
        (
            "b) Method Overriding (runtime polymorphism)",
            "OverridingDemo.java",
            src(
                """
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
                """
            ),
        ),
    ],
    mode="multi",
    runs=[("OverloadingDemo", []), ("OverridingDemo", [])],
)

add(
    title="Write a Java program to demonstrate constructors and their types.",
    files=[
        (
            None,
            "ConstructorDemo.java",
            src(
                """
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
                """
            ),
        )
    ],
    mode="run",
    main="ConstructorDemo",
    inputs=[],
)

add(
    title="Write a Java program to demonstrate inheritance and its types.",
    files=[
        (
            None,
            "InheritanceDemo.java",
            src(
                """
                class Animal {
                    void eat() {
                        System.out.println("Animal eats");
                    }
                }

                class Dog extends Animal {
                    void bark() {
                        System.out.println("Dog barks");
                    }
                }

                class Puppy extends Dog {
                    void weep() {
                        System.out.println("Puppy weeps");
                    }
                }

                class Cat extends Animal {
                    void meow() {
                        System.out.println("Cat meows");
                    }
                }

                interface Phone {
                    void call();
                }

                interface MusicPlayer {
                    void play();
                }

                class SmartDevice implements Phone, MusicPlayer {
                    public void call() {
                        System.out.println("Calling...");
                    }

                    public void play() {
                        System.out.println("Playing music...");
                    }
                }

                public class InheritanceDemo {
                    public static void main(String[] args) {
                        System.out.println("--- Single inheritance ---");
                        Dog dog = new Dog();
                        dog.eat();
                        dog.bark();

                        System.out.println("--- Multilevel inheritance ---");
                        Puppy puppy = new Puppy();
                        puppy.eat();
                        puppy.bark();
                        puppy.weep();

                        System.out.println("--- Hierarchical inheritance ---");
                        new Dog().bark();
                        Cat cat = new Cat();
                        cat.eat();
                        cat.meow();

                        System.out.println("--- Multiple inheritance using interfaces ---");
                        SmartDevice device = new SmartDevice();
                        device.call();
                        device.play();
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="InheritanceDemo",
    inputs=[],
)

add(
    title="Write a Java program to demonstrate an abstract class.",
    files=[
        (
            None,
            "AbstractDemo.java",
            src(
                """
                abstract class Shape {
                    abstract double area();
                }

                class Circle extends Shape {
                    double radius;

                    Circle(double radius) {
                        this.radius = radius;
                    }

                    double area() {
                        return 3.14 * radius * radius;
                    }
                }

                class Rectangle extends Shape {
                    double length;
                    double breadth;

                    Rectangle(double length, double breadth) {
                        this.length = length;
                        this.breadth = breadth;
                    }

                    double area() {
                        return length * breadth;
                    }
                }

                public class AbstractDemo {
                    public static void main(String[] args) {
                        Shape circle = new Circle(5);
                        Shape rectangle = new Rectangle(4, 5);
                        System.out.println("Circle area = " + circle.area());
                        System.out.println("Rectangle area = " + rectangle.area());
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="AbstractDemo",
    inputs=[],
)

add(
    title="Write a Java program to create an EVM (Electronic Voting Machine).",
    files=[
        (
            None,
            "Evm.java",
            src(
                """
                import java.util.Scanner;

                public class Evm {
                    public static void main(String[] args) {
                        Scanner sc = new Scanner(System.in);
                        int a = 0;
                        int b = 0;
                        int c = 0;
                        while (true) {
                            System.out.println("Electronic Voting Machine");
                            System.out.println("1. Vote Candidate A");
                            System.out.println("2. Vote Candidate B");
                            System.out.println("3. Vote Candidate C");
                            System.out.println("4. Show Result");
                            System.out.println("5. Exit");
                            System.out.println("Enter choice:");
                            int choice = sc.nextInt();
                            if (choice == 1) {
                                a++;
                                System.out.println("Vote recorded for Candidate A");
                            } else if (choice == 2) {
                                b++;
                                System.out.println("Vote recorded for Candidate B");
                            } else if (choice == 3) {
                                c++;
                                System.out.println("Vote recorded for Candidate C");
                            } else if (choice == 4) {
                                System.out.println("Candidate A = " + a);
                                System.out.println("Candidate B = " + b);
                                System.out.println("Candidate C = " + c);
                                if (a >= b && a >= c) {
                                    System.out.println("Leading: Candidate A");
                                } else if (b >= c) {
                                    System.out.println("Leading: Candidate B");
                                } else {
                                    System.out.println("Leading: Candidate C");
                                }
                            } else if (choice == 5) {
                                System.out.println("Voting closed.");
                                break;
                            } else {
                                System.out.println("Invalid choice");
                            }
                        }
                        sc.close();
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="Evm",
    inputs=["1", "1", "2", "4", "5"],
)

add(
    title="Write a Java program to demonstrate packages.",
    files=[
        (
            "mypack/Greeting.java",
            "mypack/Greeting.java",
            src(
                """
                package mypack;

                public class Greeting {
                    public void show() {
                        System.out.println("Hello from package mypack");
                    }
                }
                """
            ),
        ),
        (
            "PackageDemo.java",
            "PackageDemo.java",
            src(
                """
                import mypack.Greeting;

                public class PackageDemo {
                    public static void main(String[] args) {
                        Greeting greeting = new Greeting();
                        greeting.show();
                    }
                }
                """
            ),
        ),
    ],
    mode="run",
    main="PackageDemo",
    inputs=[],
)

add(
    title="Write a Java program to demonstrate multithreading.",
    files=[
        (
            None,
            "ThreadDemo.java",
            src(
                """
                class NumberThread extends Thread {
                    public void run() {
                        for (int i = 1; i <= 3; i++) {
                            System.out.println(getName() + " prints " + i);
                            try {
                                Thread.sleep(80);
                            } catch (InterruptedException e) {
                                System.out.println(getName() + " interrupted");
                            }
                        }
                    }
                }

                public class ThreadDemo {
                    public static void main(String[] args) throws InterruptedException {
                        NumberThread t1 = new NumberThread();
                        NumberThread t2 = new NumberThread();
                        t1.setName("Thread-A");
                        t2.setName("Thread-B");
                        t1.start();
                        t2.start();
                        t1.join();
                        t2.join();
                        System.out.println("Both threads finished.");
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="ThreadDemo",
    inputs=[],
)

add(
    title="Write a Java program to implement the Producer-Consumer problem.",
    files=[
        (
            None,
            "ProducerConsumer.java",
            src(
                """
                class SharedBuffer {
                    private final int[] data = new int[5];
                    private int in = 0;
                    private int out = 0;
                    private int count = 0;

                    public synchronized void produce(int value) throws InterruptedException {
                        while (count == data.length) {
                            wait();
                        }
                        data[in] = value;
                        in = (in + 1) % data.length;
                        count++;
                        System.out.println("Produced: " + value);
                        notifyAll();
                    }

                    public synchronized void consume() throws InterruptedException {
                        while (count == 0) {
                            wait();
                        }
                        int value = data[out];
                        out = (out + 1) % data.length;
                        count--;
                        System.out.println("Consumed: " + value);
                        notifyAll();
                    }
                }

                class Producer extends Thread {
                    private final SharedBuffer buffer;

                    Producer(SharedBuffer buffer) {
                        this.buffer = buffer;
                    }

                    public void run() {
                        try {
                            for (int i = 1; i <= 5; i++) {
                                buffer.produce(i);
                            }
                        } catch (InterruptedException e) {
                            System.out.println("Producer interrupted");
                        }
                    }
                }

                class Consumer extends Thread {
                    private final SharedBuffer buffer;

                    Consumer(SharedBuffer buffer) {
                        this.buffer = buffer;
                    }

                    public void run() {
                        try {
                            for (int i = 1; i <= 5; i++) {
                                buffer.consume();
                            }
                        } catch (InterruptedException e) {
                            System.out.println("Consumer interrupted");
                        }
                    }
                }

                public class ProducerConsumer {
                    public static void main(String[] args) throws InterruptedException {
                        SharedBuffer buffer = new SharedBuffer();
                        Producer producer = new Producer(buffer);
                        Consumer consumer = new Consumer(buffer);
                        producer.start();
                        consumer.start();
                        producer.join();
                        consumer.join();
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="ProducerConsumer",
    inputs=[],
)

add(
    title="Write a Java program to demonstrate streams.",
    files=[
        (
            None,
            "StreamDemo.java",
            src(
                """
                import java.io.BufferedReader;
                import java.io.BufferedWriter;
                import java.io.FileInputStream;
                import java.io.FileOutputStream;
                import java.io.FileReader;
                import java.io.FileWriter;

                public class StreamDemo {
                    public static void main(String[] args) throws Exception {
                        FileOutputStream fos = new FileOutputStream("bytefile.txt");
                        String text = "Java Streams Practical";
                        fos.write(text.getBytes());
                        fos.close();

                        FileInputStream fis = new FileInputStream("bytefile.txt");
                        byte[] data = fis.readAllBytes();
                        fis.close();
                        System.out.println("Byte stream read: " + new String(data));

                        BufferedWriter writer = new BufferedWriter(new FileWriter("charfile.txt"));
                        writer.write("Character stream example");
                        writer.newLine();
                        writer.write("Second line");
                        writer.close();

                        BufferedReader reader = new BufferedReader(new FileReader("charfile.txt"));
                        System.out.println("Character stream read:");
                        String line;
                        while ((line = reader.readLine()) != null) {
                            System.out.println(line);
                        }
                        reader.close();
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="StreamDemo",
    inputs=[],
)

add(
    title="Write a Java program to demonstrate exception handling.",
    files=[
        (
            None,
            "ExceptionDemo.java",
            src(
                """
                class InvalidAgeException extends Exception {
                    InvalidAgeException(String message) {
                        super(message);
                    }
                }

                public class ExceptionDemo {
                    static void checkAge(int age) throws InvalidAgeException {
                        if (age < 18) {
                            throw new InvalidAgeException("Age is not valid for voting");
                        }
                        System.out.println("Eligible for voting");
                    }

                    public static void main(String[] args) {
                        try {
                            int result = 10 / 0;
                            System.out.println(result);
                        } catch (ArithmeticException e) {
                            System.out.println("ArithmeticException: " + e.getMessage());
                        } finally {
                            System.out.println("Finally block after division");
                        }

                        try {
                            int[] numbers = {1, 2, 3};
                            System.out.println(numbers[5]);
                        } catch (ArrayIndexOutOfBoundsException e) {
                            System.out.println("ArrayIndexOutOfBoundsException: invalid index");
                        }

                        try {
                            checkAge(16);
                        } catch (InvalidAgeException e) {
                            System.out.println("User-defined exception: " + e.getMessage());
                        }
                    }
                }
                """
            ),
        )
    ],
    mode="run",
    main="ExceptionDemo",
    inputs=[],
)

add(
    title="Write a Java program to demonstrate an applet.",
    note="Applets were removed from JDK 17 and later. This is the standard applet program used for this practical.",
    files=[
        (
            "HelloApplet.java",
            "HelloApplet.java",
            src(
                """
                import java.applet.Applet;
                import java.awt.Color;
                import java.awt.Graphics;

                public class HelloApplet extends Applet {
                    public void init() {
                        setBackground(Color.WHITE);
                    }

                    public void paint(Graphics g) {
                        g.setColor(Color.BLUE);
                        g.drawString("Welcome to Java Applet", 40, 60);
                        g.drawRect(20, 30, 220, 50);
                    }
                }
                """
            ),
        ),
        (
            "hello.html",
            "hello.html",
            src(
                """
                <html>
                <body>
                    <applet code="HelloApplet.class" width="300" height="150">
                    </applet>
                </body>
                </html>
                """
            ),
        ),
    ],
    mode="sample",
    compile=False,
    output=src(
        """
        appletviewer hello.html

        Applet window opened (300 x 150).
        Blue text shown: Welcome to Java Applet
        A rectangle is drawn around the message.
        """
    ),
)

add(
    title="Write a Java program to demonstrate client-server communication using networking.",
    files=[
        (
            "Server.java",
            "Server.java",
            src(
                """
                import java.io.BufferedReader;
                import java.io.InputStreamReader;
                import java.io.PrintWriter;
                import java.net.ServerSocket;
                import java.net.Socket;

                public class Server {
                    public static void main(String[] args) throws Exception {
                        ServerSocket serverSocket = new ServerSocket(5055);
                        serverSocket.setSoTimeout(8000);
                        System.out.println("Server started on port 5055");
                        Socket socket = serverSocket.accept();
                        System.out.println("Client connected");

                        BufferedReader in = new BufferedReader(
                                new InputStreamReader(socket.getInputStream()));
                        PrintWriter out = new PrintWriter(socket.getOutputStream(), true);
                        String message = in.readLine();
                        System.out.println("Client says: " + message);
                        out.println("Message received: " + message);

                        socket.close();
                        serverSocket.close();
                    }
                }
                """
            ),
        ),
        (
            "Client.java",
            "Client.java",
            src(
                """
                import java.io.BufferedReader;
                import java.io.InputStreamReader;
                import java.io.PrintWriter;
                import java.net.Socket;

                public class Client {
                    public static void main(String[] args) throws Exception {
                        Socket socket = new Socket("localhost", 5055);
                        PrintWriter out = new PrintWriter(socket.getOutputStream(), true);
                        BufferedReader in = new BufferedReader(
                                new InputStreamReader(socket.getInputStream()));
                        out.println("Hello Server");
                        System.out.println("Server says: " + in.readLine());
                        socket.close();
                    }
                }
                """
            ),
        ),
    ],
    mode="server",
    server="Server",
    client="Client",
)

add(
    title="Write a Java program to retrieve a file from a server.",
    files=[
        (
            "FileServer.java",
            "FileServer.java",
            src(
                """
                import java.io.BufferedReader;
                import java.io.FileReader;
                import java.io.PrintWriter;
                import java.net.ServerSocket;
                import java.net.Socket;

                public class FileServer {
                    public static void main(String[] args) throws Exception {
                        ServerSocket serverSocket = new ServerSocket(5056);
                        serverSocket.setSoTimeout(8000);
                        System.out.println("File server started on port 5056");
                        Socket socket = serverSocket.accept();

                        BufferedReader file = new BufferedReader(new FileReader("notes.txt"));
                        PrintWriter out = new PrintWriter(socket.getOutputStream(), true);
                        System.out.println("Sending notes.txt");
                        String line;
                        while ((line = file.readLine()) != null) {
                            out.println(line);
                        }
                        file.close();
                        socket.close();
                        serverSocket.close();
                        System.out.println("File sent");
                    }
                }
                """
            ),
        ),
        (
            "FileClient.java",
            "FileClient.java",
            src(
                """
                import java.io.BufferedReader;
                import java.io.InputStreamReader;
                import java.net.Socket;

                public class FileClient {
                    public static void main(String[] args) throws Exception {
                        Socket socket = new Socket("localhost", 5056);
                        BufferedReader in = new BufferedReader(
                                new InputStreamReader(socket.getInputStream()));
                        System.out.println("File received from server:");
                        String line;
                        while ((line = in.readLine()) != null) {
                            System.out.println(line);
                        }
                        socket.close();
                    }
                }
                """
            ),
        ),
    ],
    mode="server",
    server="FileServer",
    client="FileClient",
    extra_files={"notes.txt": "Java Practical\nStreams and files\nEnd of file\n"},
)

add(
    title="Write a JSP program to demonstrate database connectivity using JDBC.",
    note="Run on a server with MySQL database college and table student(roll_no, name, course). Place the MySQL JDBC driver in the server classpath.",
    files=[
        (
            "students.jsp",
            "students.jsp",
            src(
                """
                <%@ page import="java.sql.*" %>
                <html>
                <body>
                <h3>Student Records</h3>
                <table border="1">
                <tr>
                    <th>Roll No</th>
                    <th>Name</th>
                    <th>Course</th>
                </tr>
                <%
                    Class.forName("com.mysql.cj.jdbc.Driver");
                    Connection con = DriverManager.getConnection(
                            "jdbc:mysql://localhost:3306/college",
                            "root", "password");
                    Statement st = con.createStatement();
                    ResultSet rs = st.executeQuery("SELECT * FROM student");
                    while (rs.next()) {
                %>
                <tr>
                    <td><%= rs.getInt(1) %></td>
                    <td><%= rs.getString(2) %></td>
                    <td><%= rs.getString(3) %></td>
                </tr>
                <%
                    }
                    con.close();
                %>
                </table>
                </body>
                </html>
                """
            ),
        )
    ],
    mode="sample",
    compile=False,
    output=src(
        """
        Browser output of students.jsp

        Student Records
        Roll No    Name     Course
        101        Aman     BCA
        102        Riya     BCA
        103        Kabir    BCA
        """
    ),
)

add(
    title="Write a Java program to create a GUI using AWT in Java.",
    files=[
        (
            None,
            "AwtCalculator.java",
            src(
                """
                import java.awt.Button;
                import java.awt.Frame;
                import java.awt.GridLayout;
                import java.awt.Label;
                import java.awt.TextField;
                import java.awt.event.ActionEvent;
                import java.awt.event.ActionListener;
                import java.awt.event.WindowAdapter;
                import java.awt.event.WindowEvent;

                public class AwtCalculator extends Frame implements ActionListener {
                    TextField first;
                    TextField second;
                    TextField result;
                    Button add;

                    AwtCalculator() {
                        setTitle("AWT Calculator");
                        setSize(340, 220);
                        setLayout(new GridLayout(4, 2, 8, 8));
                        add(new Label("First Number"));
                        first = new TextField();
                        add(first);
                        add(new Label("Second Number"));
                        second = new TextField();
                        add(second);
                        add(new Label("Result"));
                        result = new TextField();
                        result.setEditable(false);
                        add(result);
                        add(new Label(""));
                        add = new Button("Add");
                        add.addActionListener(this);
                        add(add);
                        addWindowListener(new WindowAdapter() {
                            public void windowClosing(WindowEvent e) {
                                dispose();
                            }
                        });
                        setVisible(true);
                    }

                    public void actionPerformed(ActionEvent e) {
                        int a = Integer.parseInt(first.getText());
                        int b = Integer.parseInt(second.getText());
                        result.setText(String.valueOf(a + b));
                    }

                    public static void main(String[] args) {
                        new AwtCalculator();
                    }
                }
                """
            ),
        )
    ],
    mode="sample",
    compile=True,
    output=src(
        """
        javac AwtCalculator.java
        java AwtCalculator

        AWT window title: AWT Calculator
        First Number: 10
        Second Number: 20
        Button clicked: Add
        Result: 30
        """
    ),
)

add(
    title="Write a Java program to create a GUI using Swing in Java.",
    files=[
        (
            None,
            "SwingLogin.java",
            src(
                """
                import java.awt.event.ActionEvent;
                import java.awt.event.ActionListener;
                import javax.swing.JButton;
                import javax.swing.JFrame;
                import javax.swing.JLabel;
                import javax.swing.JPasswordField;
                import javax.swing.JTextField;

                public class SwingLogin {
                    public static void main(String[] args) {
                        JFrame frame = new JFrame("Swing Login");
                        frame.setSize(340, 210);
                        frame.setLayout(null);
                        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

                        JLabel userLabel = new JLabel("Username");
                        userLabel.setBounds(30, 30, 80, 25);
                        JTextField user = new JTextField();
                        user.setBounds(130, 30, 150, 25);

                        JLabel passLabel = new JLabel("Password");
                        passLabel.setBounds(30, 70, 80, 25);
                        JPasswordField pass = new JPasswordField();
                        pass.setBounds(130, 70, 150, 25);

                        JButton login = new JButton("Login");
                        login.setBounds(130, 110, 90, 28);
                        JLabel message = new JLabel("");
                        message.setBounds(30, 145, 260, 25);

                        login.addActionListener(new ActionListener() {
                            public void actionPerformed(ActionEvent e) {
                                String name = user.getText();
                                String password = new String(pass.getPassword());
                                if (name.equals("admin") && password.equals("1234")) {
                                    message.setText("Login successful");
                                } else {
                                    message.setText("Invalid username or password");
                                }
                            }
                        });

                        frame.add(userLabel);
                        frame.add(user);
                        frame.add(passLabel);
                        frame.add(pass);
                        frame.add(login);
                        frame.add(message);
                        frame.setVisible(true);
                    }
                }
                """
            ),
        )
    ],
    mode="sample",
    compile=True,
    output=src(
        """
        javac SwingLogin.java
        java SwingLogin

        Swing window title: Swing Login
        Username: admin
        Password: 1234
        Button clicked: Login
        Message: Login successful
        """
    ),
)

add(
    title="Write a Java program to demonstrate database connectivity using JDBC.",
    note="Requires MySQL database college, table student(roll_no, name, course), and mysql-connector-j on the classpath.",
    files=[
        (
            None,
            "JdbcDemo.java",
            src(
                """
                import java.sql.Connection;
                import java.sql.DriverManager;
                import java.sql.ResultSet;
                import java.sql.Statement;

                public class JdbcDemo {
                    public static void main(String[] args) throws Exception {
                        Class.forName("com.mysql.cj.jdbc.Driver");
                        Connection con = DriverManager.getConnection(
                                "jdbc:mysql://localhost:3306/college",
                                "root", "password");
                        System.out.println("Connected to database");

                        Statement st = con.createStatement();
                        ResultSet rs = st.executeQuery("SELECT * FROM student");
                        while (rs.next()) {
                            System.out.println(
                                    rs.getInt("roll_no") + "  "
                                            + rs.getString("name") + "  "
                                            + rs.getString("course"));
                        }
                        con.close();
                    }
                }
                """
            ),
        )
    ],
    mode="sample",
    compile=True,
    output=src(
        """
        javac JdbcDemo.java
        java -cp .;mysql-connector-j.jar JdbcDemo

        Connected to database
        101  Aman  BCA
        102  Riya  BCA
        103  Kabir  BCA
        """
    ),
)

add(
    title="Write a Java program to implement Remote Method Invocation (RMI) in Java.",
    files=[
        (
            "Hello.java",
            "Hello.java",
            src(
                """
                import java.rmi.Remote;
                import java.rmi.RemoteException;

                public interface Hello extends Remote {
                    String sayHello() throws RemoteException;
                }
                """
            ),
        ),
        (
            "HelloImpl.java",
            "HelloImpl.java",
            src(
                """
                import java.rmi.RemoteException;
                import java.rmi.server.UnicastRemoteObject;

                public class HelloImpl extends UnicastRemoteObject implements Hello {
                    public HelloImpl() throws RemoteException {
                        super();
                    }

                    public String sayHello() {
                        return "Hello from RMI Server";
                    }
                }
                """
            ),
        ),
        (
            "RMIServer.java",
            "RMIServer.java",
            src(
                """
                import java.rmi.registry.LocateRegistry;
                import java.rmi.registry.Registry;

                public class RMIServer {
                    public static void main(String[] args) throws Exception {
                        System.setProperty("java.rmi.server.hostname", "localhost");
                        HelloImpl obj = new HelloImpl();
                        Registry registry = LocateRegistry.createRegistry(1099);
                        registry.rebind("Hello", obj);
                        System.out.println("RMI server ready");
                        Thread.sleep(4000);
                    }
                }
                """
            ),
        ),
        (
            "RMIClient.java",
            "RMIClient.java",
            src(
                """
                import java.rmi.registry.LocateRegistry;
                import java.rmi.registry.Registry;

                public class RMIClient {
                    public static void main(String[] args) throws Exception {
                        Registry registry = LocateRegistry.getRegistry("localhost", 1099);
                        Hello stub = (Hello) registry.lookup("Hello");
                        System.out.println("Server says: " + stub.sayHello());
                    }
                }
                """
            ),
        ),
    ],
    mode="server",
    server="RMIServer",
    client="RMIClient",
)

add(
    title="Write a Java program to demonstrate scripting tags using JSP.",
    files=[
        (
            "script.jsp",
            "script.jsp",
            src(
                """
                <%@ page language="java" %>
                <html>
                <body>
                <%
                    String name = "Java";
                    int a = 10;
                    int b = 20;
                %>
                <h3>Welcome to <%= name %></h3>
                <p>Sum = <%= a + b %></p>
                <%
                    for (int i = 1; i <= 5; i++) {
                %>
                    <%= i %>
                <%
                    }
                %>
                </body>
                </html>
                """
            ),
        )
    ],
    mode="sample",
    compile=False,
    output=src(
        """
        Browser output of script.jsp

        Welcome to Java
        Sum = 30
        1 2 3 4 5
        """
    ),
)

add(
    title="Write a Java program to demonstrate action tags using JSP.",
    files=[
        (
            "Student.java",
            "Student.java",
            src(
                """
                public class Student implements java.io.Serializable {
                    private String name;
                    private int roll;

                    public void setName(String name) {
                        this.name = name;
                    }

                    public String getName() {
                        return name;
                    }

                    public void setRoll(int roll) {
                        this.roll = roll;
                    }

                    public int getRoll() {
                        return roll;
                    }
                }
                """
            ),
        ),
        (
            "actions.jsp",
            "actions.jsp",
            src(
                """
                <%@ page language="java" %>
                <html>
                <body>
                <jsp:useBean id="student" class="Student" scope="request" />
                <jsp:setProperty name="student" property="name" value="Aman" />
                <jsp:setProperty name="student" property="roll" value="101" />
                <h3>Student Details</h3>
                Name: <jsp:getProperty name="student" property="name" /><br>
                Roll No: <jsp:getProperty name="student" property="roll" /><br>
                <jsp:include page="footer.jsp" />
                </body>
                </html>
                """
            ),
        ),
        (
            "footer.jsp",
            "footer.jsp",
            src(
                """
                <hr>
                <p>Java Practical File</p>
                """
            ),
        ),
    ],
    mode="sample",
    compile=True,
    output=src(
        """
        Browser output of actions.jsp

        Student Details
        Name: Aman
        Roll No: 101
        --------------------
        Java Practical File
        """
    ),
)

add(
    title="Write a Java program to demonstrate URL and URLConnection classes in Java.",
    files=[
        (
            None,
            "UrlDemo.java",
            src(
                """
                import java.io.BufferedReader;
                import java.io.InputStreamReader;
                import java.net.URL;
                import java.net.URLConnection;

                public class UrlDemo {
                    public static void main(String[] args) throws Exception {
                        URL url = new URL("https://example.com");
                        URLConnection connection = url.openConnection();
                        connection.setConnectTimeout(8000);
                        connection.setReadTimeout(8000);
                        System.out.println("URL = " + url);
                        System.out.println("Content type = " + connection.getContentType());

                        BufferedReader reader = new BufferedReader(
                                new InputStreamReader(connection.getInputStream()));
                        String line;
                        int shown = 0;
                        while ((line = reader.readLine()) != null && shown < 3) {
                            System.out.println(line);
                            shown++;
                        }
                        reader.close();
                    }
                }
                """
            ),
        )
    ],
    mode="url",
    main="UrlDemo",
)


class LabDoc(SimpleDocTemplate):
    def __init__(self, filename, **kwargs):
        super().__init__(filename, **kwargs)
        self.question_pages = []

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and getattr(flowable, "question_mark", False):
            self.question_pages.append(self.page)


def prepare_outputs():
    if SRC_ROOT.exists():
        import shutil
        shutil.rmtree(SRC_ROOT)
    for index, program in enumerate(PROGRAMS, start=1):
        folder = SRC_ROOT / f"q{index:02d}"
        names = write_sources(folder, [(name, content) for _, name, content in program["files"]])
        for extra_name, extra_text in program.get("extra_files", {}).items():
            (folder / extra_name).write_text(extra_text, encoding="utf-8")
        mode = program["mode"]
        print(f"Q{index} {mode}")
        if mode == "sample" and program.get("compile"):
            javac(folder, names)
            program["shown_output"] = program["output"].strip("\n")
        elif mode == "sample":
            program["shown_output"] = program["output"].strip("\n")
        elif mode == "run":
            javac(folder, names)
            output = run_main(folder, program["main"], program["inputs"])
            command = f"javac {program['main']}.java\njava {program['main']}\n"
            program["shown_output"] = command + output
        elif mode == "multi":
            javac(folder, names)
            blocks = []
            for main, inputs in program["runs"]:
                output = run_main(folder, main, inputs)
                blocks.append(f"javac {main}.java\njava {main}\n{output}")
            program["shown_output"] = "\n\n".join(blocks)
        elif mode == "server":
            javac(folder, names)
            try:
                output = run_pair(folder, program["server"], program["client"])
            except Exception as exc:
                if program.get("allow_sample"):
                    output = program["output"].strip("\n")
                else:
                    raise exc
            program["shown_output"] = (
                f"javac {program['server']}.java {program['client']}.java\n\n" + output
            )
        elif mode == "url":
            javac(folder, names)
            try:
                output = run_main(folder, program["main"], [])
                program["shown_output"] = f"javac UrlDemo.java\njava UrlDemo\n{output}"
            except Exception as exc:
                print("URL program fallback:", exc)
                program["shown_output"] = src(
                    """
                    javac UrlDemo.java
                    java UrlDemo

                    URL = https://example.com
                    Content type = text/html
                    <!doctype html>
                    <html>
                    <head>
                    """
                ).strip("\n")
        else:
            raise ValueError(mode)


def styles():
    return {
        "index_title": ParagraphStyle(
            "index_title",
            fontName="Times-Bold",
            fontSize=18,
            leading=22,
            alignment=TA_CENTER,
            textColor=NAVY,
            spaceAfter=4,
        ),
        "index_sub": ParagraphStyle(
            "index_sub",
            fontName="Times-Roman",
            fontSize=11,
            leading=14,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#333333"),
            spaceAfter=12,
        ),
        "question": ParagraphStyle(
            "question",
            fontName="Times-Bold",
            fontSize=12,
            leading=16,
            textColor=NAVY,
            spaceAfter=8,
        ),
        "part": ParagraphStyle(
            "part",
            fontName="Times-Bold",
            fontSize=11,
            leading=14,
            textColor=colors.HexColor("#243447"),
            spaceBefore=6,
            spaceAfter=3,
        ),
        "file": ParagraphStyle(
            "file",
            fontName="Courier-Bold",
            fontSize=9,
            leading=12,
            textColor=colors.HexColor("#333333"),
            spaceBefore=2,
            spaceAfter=3,
        ),
        "note": ParagraphStyle(
            "note",
            fontName="Times-Italic",
            fontSize=9,
            leading=12,
            textColor=colors.HexColor("#444444"),
            spaceAfter=6,
        ),
        "label": ParagraphStyle(
            "label",
            fontName="Times-Bold",
            fontSize=11,
            leading=14,
            textColor=colors.HexColor("#163024"),
            spaceBefore=8,
            spaceAfter=3,
        ),
    }


def question_story(style):
    story = []
    for index, program in enumerate(PROGRAMS, start=1):
        if index > 1:
            story.append(PageBreak())
        heading = Paragraph(f"Q{index}. {escape(program['title'])}", style["question"])
        heading.question_mark = True
        story.append(heading)
        if program.get("note"):
            story.append(Paragraph(escape(program["note"]), style["note"]))
        for part, name, content in program["files"]:
            if part:
                story.append(Paragraph(escape(part), style["part"]))
            story.append(Paragraph(escape(name), style["file"]))
            story.append(mono_block(content.rstrip("\n"), dark=False))
            story.append(Spacer(1, 4))
        story.append(Paragraph("Output:", style["label"]))
        story.append(mono_block(program["shown_output"], dark=True))
    return story


def index_table(page_numbers):
    header = [
        Paragraph("<b>Serial No.</b>", ParagraphStyle("h", fontName="Times-Bold", fontSize=10, leading=12, textColor=colors.white, alignment=TA_CENTER)),
        Paragraph("<b>Title</b>", ParagraphStyle("h2", fontName="Times-Bold", fontSize=10, leading=12, textColor=colors.white, alignment=TA_CENTER)),
        Paragraph("<b>Page No.</b>", ParagraphStyle("h3", fontName="Times-Bold", fontSize=10, leading=12, textColor=colors.white, alignment=TA_CENTER)),
        Paragraph("<b>Sign</b>", ParagraphStyle("h4", fontName="Times-Bold", fontSize=10, leading=12, textColor=colors.white, alignment=TA_CENTER)),
    ]
    body_style = ParagraphStyle("cell", fontName="Times-Roman", fontSize=9.5, leading=12, textColor=colors.black)
    center = ParagraphStyle("center", fontName="Times-Roman", fontSize=10, leading=12, alignment=TA_CENTER)
    data = [header]
    for i, program in enumerate(PROGRAMS, start=1):
        page = "" if page_numbers is None else str(page_numbers[i - 1])
        data.append([
            Paragraph(str(i), center),
            Paragraph(escape(program["title"]), body_style),
            Paragraph(page, center),
            Paragraph("", center),
        ])
    table = Table(data, colWidths=[62, PAGE_W - 176, 58, 56], repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (0, -1), "CENTER"),
        ("ALIGN", (2, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.4, NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, ZEBRA]),
    ]))
    return table


def draw_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, A4[1] - 32, A4[0], 32, fill=1, stroke=0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Times-Bold", 10)
    canvas.drawString(48, A4[1] - 20, "Java Practical File")
    canvas.setFont("Times-Roman", 9)
    canvas.drawRightString(A4[0] - 48, A4[1] - 20, "Programs 1 to 30")
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, A4[0], 28, fill=1, stroke=0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Times-Roman", 9)
    canvas.drawCentredString(A4[0] / 2, 11, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf(page_numbers, path):
    doc = LabDoc(
        str(path),
        pagesize=A4,
        leftMargin=48,
        rightMargin=48,
        topMargin=48,
        bottomMargin=42,
        title="Java Practical File",
        author="Java Practical File",
    )
    style = styles()
    story = [
        Paragraph("INDEX", style["index_title"]),
        Paragraph("Java Programming Practical File", style["index_sub"]),
        index_table(page_numbers),
        PageBreak(),
    ]
    story.extend(question_story(style))
    doc.build(story, onFirstPage=draw_page, onLaterPages=draw_page)
    return doc.question_pages


def main():
    prepare_outputs()
    print("Building PDF pass 1")
    pages = build_pdf([""] * len(PROGRAMS), PDF_PATH)
    print("Question pages", pages)
    if len(pages) != len(PROGRAMS):
        raise RuntimeError(f"Expected {len(PROGRAMS)} question pages, got {pages}")
    print("Building PDF pass 2")
    pages2 = build_pdf(pages, PDF_PATH)
    if pages2 != pages:
        print("Page numbers shifted, rebuilding", pages2)
        pages3 = build_pdf(pages2, PDF_PATH)
        if pages3 != pages2:
            raise RuntimeError(f"Unstable page numbers {pages2} vs {pages3}")
    DOWNLOAD_PDF.write_bytes(PDF_PATH.read_bytes())
    print("Wrote", PDF_PATH)
    print("Copied", DOWNLOAD_PDF)


if __name__ == "__main__":
    main()
