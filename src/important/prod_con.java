package important;

import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;

public class prod_con {
    private static final int ITEM_COUNT = 10;
    private static final int END_MARKER = -1;

    public static void main(String[] args) {
        BlockingQueue<Integer> queue = new ArrayBlockingQueue<>(5);

        Thread producer = new Thread(() -> {
            try {
                for (int item = 1; item <= ITEM_COUNT; item++) {
                    queue.put(item);
                    System.out.println("Produced: " + item);
                }
                queue.put(END_MARKER);
            } catch (InterruptedException exception) {
                Thread.currentThread().interrupt();
                System.err.println("Producer interrupted.");
            }
        });

        Thread consumer = new Thread(() -> {
            try {
                while (true) {
                    int item = queue.take();
                    if (item == END_MARKER) {
                        break;
                    }
                    System.out.println("Consumed: " + item);
                }
            } catch (InterruptedException exception) {
                Thread.currentThread().interrupt();
                System.err.println("Consumer interrupted.");
            }
        });

        producer.start();
        consumer.start();
        
        try {
            producer.join();
            consumer.join();
            System.out.println("Producer and consumer completed.");
        } catch (InterruptedException exception) {
            Thread.currentThread().interrupt();
            System.err.println("Main thread interrupted.");
        }
    }
}
