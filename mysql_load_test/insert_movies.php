<?php

$host = "127.0.0.1";
$dbname = "test";
$username = "user";
$password = "user123";

$db = new PDO(
    "mysql:host=$host;port=3306;dbname=$dbname;charset=utf8mb4",
    $username,
    $password,
    [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]
);

$adjectives = ["Dark", "Silent", "Lost", "Last", "Brave", "Secret", "Bright", "Cold", "Hidden", "Wild"];
$nouns = ["Knight", "Horizon", "City", "Shadow", "Dream", "Star", "Ocean", "River", "Signal", "Journey"];
$genres = ["Action", "Comedy", "Drama", "Sci-Fi", "Thriller", "Horror", "Animation", "Fantasy"];

$sql = "INSERT INTO movies (title, year, genre, rating) VALUES (?, ?, ?, ?)";
$stmt = $db->prepare($sql);

$start = microtime(true);

$db->beginTransaction();
for ($i = 1; $i <= 10000; $i++) {
    $title = $adjectives[array_rand($adjectives)] . " " . $nouns[array_rand($nouns)] . " " . rand(1, 999);
    $year = rand(1950, 2026);
    $genre = $genres[array_rand($genres)];
    $rating = round(rand(10, 100) / 10, 1);

    $stmt->execute([$title, $year, $genre, $rating]);
}
$db->commit();

$elapsed = round(microtime(true) - $start, 3);
echo "Вставлено строк: 10000\n";
echo "Время выполнения: {$elapsed} сек.\n";
