import org.mindrot.jbcrypt.BCrypt;

public class LoginExample {

    public static boolean login(String inputPassword, String storedPasswordHash) {
        return BCrypt.checkpw(inputPassword, storedPasswordHash);
    }

    public static void main(String[] args) {
        String password = "MySecurePassword123";
        String storedHash = BCrypt.hashpw(password, BCrypt.gensalt());

        if (login("MySecurePassword123", storedHash)) {
            System.out.println("Login success");
        } else {
            System.out.println("Login failed");
        }
    }
}