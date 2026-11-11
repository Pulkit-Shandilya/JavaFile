package important.rmi;

import java.rmi.Remote;
import java.rmi.RemoteException;

public interface RmiService extends Remote {
    String getEmployeeDetails(String employeeId) throws RemoteException;
}
