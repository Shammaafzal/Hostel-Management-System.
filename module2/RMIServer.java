import java.rmi.Naming;
import java.rmi.registry.LocateRegistry;

public class RMIServer {
    public static void main(String[] args) {
        try {
            // 1. Start the RMI Registry on port 1099
            // Without this line, your current code will throw a Connection Refused error
            LocateRegistry.createRegistry(1099);

            // 2. Create the remote object implementation
            HostelService service = new HostelServiceImpl();

            // 3. Bind the remote object to the name "HostelService"
            // Use the full URL format for better compatibility
            Naming.rebind("rmi://localhost/HostelService", service);

            System.out.println("Hostel RMI Server is running...");
            System.out.println("Wait! Please enter the room data in this terminal now...");
            
        } catch (Exception e) {
            System.err.println("Server exception: " + e.toString());
            e.printStackTrace();
        }
    }
}