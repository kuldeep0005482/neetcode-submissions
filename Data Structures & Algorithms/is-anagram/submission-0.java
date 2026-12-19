class Solution {
    public boolean isAnagram(String s, String t) {
        if(s.length() != t.length()) return false;
        HashMap<Character, Integer> map = new HashMap<>();

        for(int i = 0; i<s.length(); i++){
            char c = s.charAt(i);
            int temp = map.getOrDefault(c, 0);
            map.put(c, temp+1);
        }

        for(int i = 0; i<t.length(); i++){
            char c = t.charAt(i);
            int temp = map.getOrDefault(c, 0);
            map.put(c, temp-1);
        }
        
        for(int c : map.values()){
            if(c != 0) return false;
        }

        return true;
    }
}
