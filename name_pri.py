def pri(ch,str1,str2,str3,str4,str5):
    
    if ch=='a':
        str1+=" ***** "
        str2+=" *   * "
        str3+=" ***** "
        str4+=" *   * "
        str5+=" *   * "
    elif ch=='b':
        str1+=" ****  "
        str2+=" *   * "
        str3+=" ****  "
        str4+=" *   * "
        str5+=" ****  "
    elif ch=='c':
        str1+="  **** "
        str2+=" *     "
        str3+=" *     "
        str4+=" *     "
        str5+="  **** "
    elif ch=='d':
        str1+=" ****  "
        str2+=" *   * "
        str3+=" *   * "
        str4+=" *   * "
        str5+=" ****  "
    elif ch=='e':
        str1+=" **** "
        str2+=" *    "
        str3+=" ***  "
        str4+=" *    " 
        str5+=" **** "
    elif ch=='f':
        str1+=" ***** "
        str2+=" *     "
        str3+=" ***   "
        str4+=" *     "
        str5+=" *     "
    elif ch=='g':
        str1+="  ****  "
        str2+=" *      "
        str3+=" *  *** "
        str4+=" *    * "
        str5+="  ****  "
    elif ch=='h':
        str1+=" *   * "
        str2+=" *   * "
        str3+=" ***** "
        str4+=" *   * "
        str5+=" *   * "
    elif ch=='i':
        str1+=" ***** "
        str2+="   *   "
        str3+="   *   "
        str4+="   *   "
        str5+=" ***** "
    elif ch=='j':
        str1+=" ***** "
        str2+="   *   "
        str3+="   *   "
        str4+=" * *   "
        str5+="  *    "
    elif ch=='k':
        str1+=" *  * "
        str2+=" * *  "
        str3+=" **   "
        str4+=" * *  " 
        str5+=" *  * "
    elif ch=='l':
        str1+=" *     "
        str2+=" *     "
        str3+=" *     "
        str4+=" *     "
        str5+=" ***** "
    elif ch=='m':
        str1+="   *   *   "
        str2+="  * * * *  "
        str3+="  *  *  *  "
        str4+=" *       * "
        str5+=" *       * "
    elif ch=='n':
        str1+=" *   * "
        str2+=" **  * "
        str3+=" * * * "
        str4+=" *  ** "
        str5+=" *   * "
    elif ch=='o':
        str1+="  ****  "
        str2+=" *    * "
        str3+=" *    * "
        str4+=" *    * "
        str5+="  ****  "
    elif ch=='p':
        str1+=" ****  "
        str2+=" *   * "
        str3+=" ****  "
        str4+=" *     "
        str5+=" *     " 
    elif ch=='q':
        str1+="  ****   "
        str2+=" *  * *  "
        str3+=" *   *   " 
        str4+="  *** *  "
        str5+="       * "
    elif ch=='r':
        str1+=" ***   "
        str2+=" *  *  "
        str3+=" ***   "
        str4+=" *  *  "
        str5+=" *   * "
    elif ch=='s':
        str1+="  ***** "
        str2+=" *      "
        str3+="  ****  "
        str4+="      * "
        str5+=" *****  "
    elif ch=='t':
        str1+=" ***** "
        str2+="   *   "
        str3+="   *   "
        str4+="   *   "
        str5+="   *   "
    elif ch=='u':
        str1+=" *   * "
        str2+=" *   * "
        str3+=" *   * "
        str4+=" *   * "
        str5+="  ***  "
    elif ch=='v':
        str1+=" *     * "
        str2+=" *     * "
        str3+="  *   *  "
        str4+="   * *   "
        str5+="    *    "
    elif ch=='w':
        str1+=" *       * "
        str2+=" *       * "
        str3+=" *   *   * "
        str4+="  * * * *  "
        str5+="   *   *   "
    elif ch=='x':
        str1+=" *   * "
        str2+="  * *  "
        str3+="   *   "
        str4+="  * *  "
        str5+=" *   * "
    elif ch=='y':
        str1+=" *   * "
        str2+="  * *  "
        str3+="   *   "
        str4+="   *   "
        str5+="   *   "
    elif ch=='z':
        str1+="  ***** "
        str2+="     *  "
        str3+="    *   "
        str4+="   *    "
        str5+="  ***** "
    elif ch=='.':
        str1+="  ** **  "
        str2+=" *  *  * "
        str3+="  *   *  "
        str4+="   * *   "
        str5+="    *    "

    return str1,str2,str3,str4,str5

str10=input("enter name : ")
s1=" "
s2=" "
s3=" "
s4=" "
s5=" "

for ch in str10:
    s1,s2,s3,s4,s5=pri(ch,s1,s2,s3,s4,s5)

print(s1,end='\n')
print(s2,end='\n')
print(s3,end='\n')
print(s4,end='\n')
print(s5,end='\n')

