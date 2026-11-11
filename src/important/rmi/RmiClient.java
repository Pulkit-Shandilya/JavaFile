package important.rmi;

import java.rmi.Naming;
import java.util.Scanner;

public class RmiClient {
    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in)) {
            RmiService service =
                (RmiService) Naming.lookup("rmi://localhost/EmployeeService");

            System.out.print("Enter employee ID: ");
            String employeeId = scanner.nextLine();
            System.out.println(service.getEmployeeDetails(employeeId));
        } catch (Exception exception) {
            System.err.println("RMI client error: " + exception.getMessage());
            exception.printStackTrace();
        }
    }
}
