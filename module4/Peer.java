import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.net.ServerSocket;
import java.net.Socket;
import java.util.Scanner;

public class Peer {

    static final String SHARED_FOLDER = "shared_files";

    public static void main(String[] args) throws Exception {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter port to run peer server: ");
        int port = sc.nextInt();

        // Start server thread
        new Thread(() -> startServer(port)).start();

        while (true) {
            System.out.println("\n1. Download file from peer");
            System.out.println("2. Exit");
            System.out.print("Choice: ");

            int choice = sc.nextInt();
            sc.nextLine();

            if (choice == 1) {
                System.out.print("Peer IP: ");
                String ip = sc.nextLine();

                System.out.print("Peer Port: ");
                int peerPort = sc.nextInt();
                sc.nextLine();

                System.out.print("File name: ");
                String fileName = sc.nextLine();

                downloadFile(ip, peerPort, fileName);
            } else {
                System.exit(0);
            }
        }
    }

    // SERVER PART
    static void startServer(int port) {
        try {
            ServerSocket serverSocket = new ServerSocket(port);
            System.out.println("Peer server started on port " + port);

            while (true) {
                Socket socket = serverSocket.accept();
                new Thread(() -> sendFile(socket)).start();
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    static void sendFile(Socket socket) {
        try {
            DataInputStream in = new DataInputStream(socket.getInputStream());
            DataOutputStream out = new DataOutputStream(socket.getOutputStream());

            String fileName = in.readUTF();
            File file = new File(SHARED_FOLDER + "/" + fileName);

            if (!file.exists()) {
                out.writeLong(-1);
                socket.close();
                return;
            }

            out.writeLong(file.length());

            FileInputStream fis = new FileInputStream(file);
            byte[] buffer = new byte[4096];
            int bytes;

            while ((bytes = fis.read(buffer)) != -1) {
                out.write(buffer, 0, bytes);
            }

            fis.close();
            socket.close();

            System.out.println("Sent file: " + fileName);

        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    // CLIENT PART
    static void downloadFile(String ip, int port, String fileName) {
        try {
            Socket socket = new Socket(ip, port);

            DataOutputStream out = new DataOutputStream(socket.getOutputStream());
            DataInputStream in = new DataInputStream(socket.getInputStream());

            out.writeUTF(fileName);

            long fileSize = in.readLong();
            if (fileSize == -1) {
                System.out.println("File not found on peer.");
                socket.close();
                return;
            }

            FileOutputStream fos = new FileOutputStream("downloaded_" + fileName);
            byte[] buffer = new byte[4096];
            int bytes;

            while (fileSize > 0 &&
                    (bytes = in.read(buffer, 0, (int)Math.min(buffer.length, fileSize))) != -1) {
                fos.write(buffer, 0, bytes);
                fileSize -= bytes;
            }

            fos.close();
            socket.close();

            System.out.println("File downloaded successfully!");

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
