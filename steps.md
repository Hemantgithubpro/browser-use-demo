

## For Logged in Browser

1. Open the browser and navigate to the website.
2. ```
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
--remote-debugging-port=9222 \
--user-data-dir=/tmp/browseruse-profile
```

3. Open a new terminal and run the following command to connect to the browser:
   ```
  python attach.py
    ```

