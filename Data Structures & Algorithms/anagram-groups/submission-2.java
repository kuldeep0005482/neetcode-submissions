class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        HashMap<String, List<String>> result = new HashMap<>();

        for(String s : strs){
            char[] charArray = s.toCharArray();
            Arrays.sort(charArray);
            String sortedString = new String(charArray);

            if(!result.containsKey(sortedString)){
                List<String> l = new ArrayList<>();
                result.put(sortedString, l);
            }
            result.get(sortedString).add(s);
        }

        return new ArrayList<>(result.values());
    }
}
