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
