package important.rmi;

import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;

public class RmiServiceImpl extends UnicastRemoteObject implements RmiService {
    public RmiServiceImpl() throws RemoteException {
        super();
    }

    @Override
    public String getEmployeeDetails(String employeeId) throws RemoteException {
        if ("101".equals(employeeId)) {
            return "Employee ID: 101, Name: Pulkit, Department: IT";
        }
        return "Employee not found.";
    }
}
