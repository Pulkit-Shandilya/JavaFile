import java.util.Scanner;
/**
 * largenum
 */
public class largenum {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        System.out.print("Enter the first number: ");
        long num1 = scanner.nextLong();
        System.out.print("Enter the second number: ");
        long num2 = scanner.nextLong();
        System.out.print("Enter the third number: ");
        long num3 = scanner.nextLong();
    
        // int high = (num1 > num2) ? ((num1 > num3) ? (int) num1 : (int) num3) : ((num2 > num3) ? (int) num2 : (int) num3);
        
        int high = (num1 > num2) ? ((num1 > num3) ? (int) num1 : (int) num3) : (int) num2;
        System.out.println("The largest number is: " + high);
    }
}