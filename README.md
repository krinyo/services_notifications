# Notification Service

This is a **notification service** designed to send messages through various channels and integrate with delivery services. The project is deployed using **Docker Compose** for portability and ease of setup.

-----

## Deployment

To deploy the service, ensure you have **Docker**, **Docker Compose**, and **curl** installed.

1.  Clone the repository and navigate to the project root.
2.  Start all containers using Docker Compose. The `--build` flag is required for the first run.
    ```bash
    docker-compose up --build
    ```
3.  Run database migrations to set up the data structure.
    ```bash
    docker-compose run web python3 manage.py makemigrations
    docker-compose run web python3 manage.py migrate
    ```
4.  To stop and restart the containers, use:
    ```bash
    docker-compose down
    docker-compose start
    ```

-----

## Configuration

After deployment, configure the service through the **admin panel**.

### **Admin Panel**

Access the admin panel at `/panel/` on your deployed domain.

### **Delivery Services**

  * **Boxberry:** Enter your **API token**.
  * **CDEK:** Enter your **Client ID** and **Client Secret**.
  * **Russian Post:** Enter your integration details.

### **Notification Channels**

  * **WhatsApp:** If using whapi, provide the **token** and **URL**. Check the **Active** box to enable it.
  * **Email:** Provide the service email address and a one-time generated password.

-----

## Project Structure

The service consists of 5 containers:

  * **web** (`Django backend/frontend`): The core application.
  * **nginx** (`reverse proxy`): Serves static and media files.
  * **db** (`Postgresql`): The main database.
  * **redis** (`message broker`): Handles communication between services.
  * **celery & beat**: Manages asynchronous tasks and scheduled jobs.

-----

## 📈 Key Features

  * **Orders:** View order data, typically received from an external source like Tilda.
  * **Tasks:** Monitor and adjust task intervals for order status updates.