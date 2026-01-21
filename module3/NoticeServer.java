import com.sun.net.httpserver.*;
import java.io.*;
import java.net.InetSocketAddress;
import java.util.*;

public class NoticeServer {

    static List<Notice> notices = new ArrayList<>();

    public static void main(String[] args) throws Exception {

        HttpServer server = HttpServer.create(new InetSocketAddress(8000), 0);

        // POST – add notice
        server.createContext("/addNotice", exchange -> {

            exchange.getResponseHeaders().add("Access-Control-Allow-Origin", "*");

            if ("POST".equals(exchange.getRequestMethod())) {

                InputStream is = exchange.getRequestBody();
                BufferedReader br = new BufferedReader(new InputStreamReader(is));
                String data = br.readLine();   // title|message|date

                if (data != null) {
                    String[] parts = data.split("\\|");
                    notices.add(new Notice(parts[0], parts[1], parts[2]));
                }

                String response = "Notice Added";
                exchange.sendResponseHeaders(200, response.getBytes().length);
                OutputStream os = exchange.getResponseBody();
                os.write(response.getBytes());
                os.close();
            }
        });

        // GET – view notices
        server.createContext("/notices", exchange -> {

            exchange.getResponseHeaders().add("Access-Control-Allow-Origin", "*");

            if ("GET".equals(exchange.getRequestMethod())) {

                StringBuilder response = new StringBuilder();
                for (Notice n : notices) {
                    response.append(n.title)
                            .append(" : ")
                            .append(n.message)
                            .append(" (")
                            .append(n.date)
                            .append(")\n");
                }

                byte[] bytes = response.toString().getBytes();
                exchange.sendResponseHeaders(200, bytes.length);
                OutputStream os = exchange.getResponseBody();
                os.write(bytes);
                os.close();
            }
        });

        server.start();
        System.out.println("Notice Server running on port 8000");
    }
}
