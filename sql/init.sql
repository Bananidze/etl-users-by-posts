CREATE TABLE IF NOT EXISTS raw_user_s_by_posts (
    post_id INT PRIMARY KEY,
    user_id INT,
    title TEXT,
    body TEXT
);
