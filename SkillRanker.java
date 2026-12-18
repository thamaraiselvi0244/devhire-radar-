import java.io.*;
import java.util.*;

public class SkillRanker {
    static class SkillCount implements Comparable<SkillCount> {
        String skill;
        int count;

        SkillCount(String skill, int count) {
            this.skill = skill;
            this.count = count;
        }

        @Override
        public int compareTo(SkillCount other) {
            return Integer.compare(other.count, this.count);
        }
    }

    public static void main(String[] args) {
        List<String> trackedSkills = Arrays.asList(
            "python", "java", "sql", "react", "aws", "docker", "git", "api", "spring", "pandas", "linux"
        );
        Map<String, Integer> freqMap = new HashMap<>();

        try (BufferedReader br = new BufferedReader(new FileReader("descriptions.txt"))) {
            String line;
            while ((line = br.readLine()) != null) {
                String lower = line.toLowerCase();
                for (String skill : trackedSkills) {
                    if (lower.contains(skill)) {
                        freqMap.put(skill.toUpperCase(), freqMap.getOrDefault(skill.toUpperCase(), 0) + 1);
                    }
                }
            }
        } catch (IOException e) {
            System.out.println("Error reading descriptions: " + e.getMessage());
            return;
        }

        PriorityQueue<SkillCount> pq = new PriorityQueue<>();
        for (Map.Entry<String, Integer> entry : freqMap.entrySet()) {
            pq.offer(new SkillCount(entry.getKey(), entry.getValue()));
        }

        System.out.println("=== Top Trending Skills (Java PriorityQueue Engine) ===");
        int rank = 1;
        while (!pq.isEmpty() && rank <= 5) {
            SkillCount top = pq.poll();
            System.out.println(rank + ". " + top.skill + " -> Mentioned in " + top.count + " jobs");
            rank++;
        }
    }
}
