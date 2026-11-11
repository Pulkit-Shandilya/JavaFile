package important.rmi;

import java.rmi.Naming;
import java.rmi.registry.LocateRegistry;

public class RmiServer {
    public static void main(String[] args) {
        try {
            LocateRegistry.createRegistry(1099);
            Naming.rebind("rmi://localhost/EmployeeService", new RmiServiceImpl());
            System.out.println("RMI server is running...");
        } catch (Exception exception) {
            System.err.println("RMI server error: " + exception.getMessage());
            exception.printStackTrace();
        }
    }
}
