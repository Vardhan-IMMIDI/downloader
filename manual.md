# CN Lab Manual for CSE

> Converted from `DOC-20260924-WA0013.pdf` (scanned pages 3–end).
> Description text is reproduced as printed in the manual (including its original wording). Source code is reproduced as printed, with **only the minimal fixes needed to make it compile and behave as intended**. Every fix is listed in a **Fixes applied** note under the program, and every C program was compiled with `gcc` and run to verify it.

---

## INDEX

| S.NO. | NAME OF THE EXPERIMENT |
|---|---|
| 1 | Study of Network devices in detail and connect the computers in Local Area Network. |
| 2 | Write a Program to implement the data link layer farming methods such as <br>i) Character stuffing ii) bit stuffing. |
| 3 | Write a Program to implement data link layer farming method checksum. |
| 4 | Write a program for Hamming Code generation for error detection and correction. |
| 5 | Write a Program to implement on a data set of characters the three CRC polynomials – CRC 12, CRC 16 and CRC CCIP. |
| 6 | Write a Program to implement Sliding window protocol for Goback N. |
| 7 | Write a Program to implement Sliding window protocol for Selective repeat. |
| 8 | Write a Program to implement Stop and Wait Protocol. |
| 9 | Write a program for congestion control using leaky bucket algorithm. |
| 10 | Write a Program to implement Dijkstra's algorithm to compute the Shortest path through a graph. |
| 11 | Write a Program to implement Distance vector routing algorithm by obtaining routing table at each node. <br>(Take an example subnet graph with weights indicating delay between nodes). |
| 12 | Write a Program to implement Broadcast tree by taking subnet of hosts. |
| 13 | Wireshark <br>i. Packet Capture Using Wire shark <br>ii. Starting Wire shark <br>iii. Viewing Captured Traffic <br>iv. Analysis and Statistics & Filters. |
| 14 | How to run Nmap scan |
| 15 | Operating System Detection using Nmap |
| 16 | Do the following using NS2 Simulator <br>i. NS2 Simulator-Introduction <br>ii. Simulate to Find the Number of Packets Dropped <br>iii. Simulate to Find the Number of Packets Dropped by TCP/UDP <br>iv. Simulate to Find the Number of Packets Dropped due to Congestion <br>v. Simulate to Compare Data Rate& Throughput. |

> **Note:** The index lists 16(ii)–16(v), but the supplied PDF only contains 16(i) (NS2 introduction). Parts ii–v are not in the file, so they are not reproduced here.

---

## 1) Study of Network devices in detail and connect the computers in Local Area Network

### a) Aim: Study of Network Devices in Detail

The following are the various Network Devices used in Computer Networks:

- Repeater
- Hub
- Switch
- Bridge
- Router
- Gate Way
- Brouter
- NIC

#### 1. Repeater:

Functions at Physical Layer. A repeater is an electronic device that receives a signal and retransmits it at a higher level and/or higher power, or onto the other side of an obstruction, so that the signal can cover longer distances. Its job is to regenerate the signal over the same network before the signal becomes too weak or corrupted to extend the length to which the signal can be transmitted over the same network. Repeaters not only amplify the signal but also regenerate it Repeater has two ports, so cannot be used to connect more than two devices.

#### 2. Hub:

An Ethernet hub, (active hub, passive hub, intelligent hub, network hub, repeater hub, hub) or concentrator is a device for connecting multiple twisted pair or fiber optic Ethernet devices together and making them act as a single network segment. Hubs work at the physical layer (layer 1) of the OSI model. The device is a form of multiport repeater. Repeater hubs also participate in collision detection, forwarding a jam signal to all ports if it detects a collision. Hubs cannot filter data, so data packets are sent to all connected devices. In other words, the collision domain of all hosts connected through Hub remains one. Also, they do not have the intelligence to find out the best path for data packets which leads to inefficiencies and wastage.

#### 3. Bridge:

A bridge is a repeater, with add on the functionality of filtering content by reading the MAC addresses of the source and destination. It is also used for interconnecting two LANs working on the same protocol. It has a single input and single output port, thus making it a 2 port device. A network bridge connects multiple network segments at the data link layer (Layer 2) of the OSI model. In Ethernet networks, the term bridge formally means a device that behaves according to the IEEE 802.1D standard. Bridges can analyze incoming data packets to determine if the bridge is able to send the given packet to another segment of the network.

#### 4. Switch:

A network switch or switching hub is a computer networking device that connects network segments. A switch is a multiport bridge with a buffer and a design that can boost its efficiency (a large number of ports imply less traffic) and performance. The term commonly refers to a network bridge that processes and routes data at the data link layer (layer 2) of the OSI model. The switch can perform error checking before forwarding data, which makes it very efficient as it does not forward packets that have errors and forward good packets selectively to the correct port only. Switches that additionally process data at the network layer (layer 3 and above) are often referred to as Layer 3 switches or multilayer switches.

#### 5. Router:

A router is an electronic device that interconnects two or more computer networks, and selectively interchanges packets of data between them. Each data packet contains address information that a router can use to determine if the source and destination are on the same network, or if the data packet must be transferred from one network to another. Where multiple routers are used in a large collection of interconnected networks, the routers exchange information about target system addresses, so that each router can build up a table showing the preferred paths between any two systems on the interconnected networks.

#### 6. Gate Way:

In a communications network, a network node equipped for interfacing with another network that uses different protocols is called a gateway.

- A gateway may contain devices such as protocol translators, impedance matching devices, rate converters, fault isolators, or signal translators as necessary to provide system interoperability. It also requires the establishment of mutually acceptable administrative procedures between both networks.
- A protocol translation/mapping gateway interconnects networks with different network protocol technologies by performing the required protocol conversions.

#### 7. Brouter:

It is also known as the bridging router is a device that combines features of both bridge and router. It can work either at the data link layer or a network layer. Working as a router, it is capable of routing packets across networks and working as the bridge, it is capable of filtering local area network traffic.

#### 8. NIC:

NIC or network interface card is a network adapter that is used to connect the computer to the network. It is installed in the computer to establish a LAN. It has a unique id that is written on the chip, and it has a connector to connect the cable to it. The cable acts as an interface between the computer and the router or modem. NIC card is a layer 2 device which means that it works on both the physical and data link layers of the network model.

#### Different Network Devices:

*[Figure: network topology diagram — a **Router** at the top connected to **Switch 1** (left) and **Switch 2** (right). Switch 1 connects to **Hub A**, which connects two computers; one of those computers connects through a **Bridge** to a segment of three further computers. Switch 2 connects to **Hub B**, which connects two computers.]*

#### Diagram shows you how to prepare Cross wired connection

| RJ45 Pin # (END 1) | Wire Color | Diagram End #1 | RJ45 Pin # (END 2) | Wire Color | Diagram End #2 |
|---|---|---|---|---|---|
| 1 | White/Orange | *(striped)* | 1 | White/Green | *(striped)* |
| 2 | Orange | *(solid)* | 2 | Green | *(solid)* |
| 3 | White/Green | *(striped)* | 3 | White/Orange | *(striped)* |
| 4 | Blue | *(solid)* | 4 | White/Brown | *(striped)* |
| 5 | White/Blue | *(striped)* | 5 | Brown | *(solid)* |
| 6 | Green | *(solid)* | 6 | Orange | *(solid)* |
| 7 | White/Brown | *(striped)* | 7 | Blue | *(solid)* |
| 8 | Brown | *(solid)* | 8 | White/Blue | *(striped)* |

#### Diagram shows you how to prepare straight through wired connection

| RJ45 Pin # (END 1) | Wire Color | Diagram End #1 | RJ45 Pin # (END 2) | Wire Color | Diagram End #2 |
|---|---|---|---|---|---|
| 1 | White/Orange | *(striped)* | 1 | White/Green | *(striped)* |
| 2 | Orange | *(solid)* | 2 | Green | *(solid)* |
| 3 | White/Green | *(striped)* | 3 | White/Orange | *(striped)* |
| 4 | Blue | *(solid)* | 4 | White/Brown | *(striped)* |
| 5 | White/Blue | *(striped)* | 5 | Brown | *(solid)* |
| 6 | Green | *(solid)* | 6 | Orange | *(solid)* |
| 7 | White/Brown | *(striped)* | 7 | Blue | *(solid)* |
| 8 | Brown | *(solid)* | 8 | White/Blue | *(striped)* |

> **Note on the source:** in the scanned manual the two tables above are identical, which cannot be right for both cable types. For a *straight-through* cable, End #2 normally has the **same** colour order as End #1 on every pin (a crossover swaps pairs 1↔3 and 2↔6). The tables are reproduced exactly as printed.

### b) Aim: Connect the computers in Local Area Network.

**Procedure: On the host computer**

On the host computer, follow these steps to share the Internet connection:

1. Log on to the host computer as Administrator or as Owner.
2. Click Start, and then click Control Panel.
3. Click Network and Internet Connections.
4. Click Network Connections.
5. Right-click the connection that you use to connect to the Internet. For example, if you connect to the Internet by using a modem, right-click the connection that you want under Dial-up / other networks available.
6. Click Properties.
7. Click the Advanced tab.
8. Under Internet Connection Sharing, select - Allow other network users to connect through this computer's Internet connection check box.
9. If you are sharing a dial-up Internet connection, select - Establish a dial-up connection whenever a computer on my network attempts to access the Internet check box if you want to permit your computer to automatically connect to the Internet.
10. Click OK. You'll receive the following message:

    > When Internet Connection Sharing is enabled, your LAN adapter will be set to use IP address 192.168.0.1. Your computer may lose connectivity with other computers on your network. If these other computers have static IP addresses, it is a good idea to set them to obtain their IP addresses automatically. Are you sure you want to enable Internet Connection Sharing?

11. Click Yes. The connection to the Internet is shared to other computers on the local area network (LAN).

The network adapter that is connected to the LAN is configured with a static IP address of 192.168.0.1 and a subnet mask of 255.255.255.0

**On the client computer**

To connect to the Internet by using the shared connection, you must confirm the LAN adapter IP configuration, and then configure the client computer. To confirm the LAN adapter IP configuration, follow these steps:

1. Log on to the client computer as Administrator or as Owner.
2. Click Start, and then click Control Panel.
3. Click Network and Internet Connections.
4. Click Network Connections.
5. Right-click Local Area Connection and then click Properties.
6. Click the General tab, click Internet Protocol (TCP/IP) in the connection uses the following items list, and then click Properties.
7. In the Internet Protocol (TCP/IP) Properties dialog box, click Obtain an IP address automatically (if it is not already selected), and then click OK.

   Note: You can also assign a unique static IP address in the range of 192.168.0.2 to 254. For example, you can assign the following static IP address, subnet mask, and default gateway:

   - IP Address 192.168.31.202
   - Subnet mask 255.255.255.0
   - Default gateway 192.168.31.1

8. In the Local Area Connection Properties dialog box, click OK.
9. Quit Control Panel.

---

## 2) AIM: Write a program to implement the data link layer framing methods such as
### i) Character stuffing ii) Bit stuffing

**DESCRIPTION:** Character Stuffing–A byte is stuffed in the message to differentiate from the delimiter. This is also called character-oriented framing or byte stuffing. Bit Stuffing–A pattern of bits of arbitrary length is stuffed in the message to differentiate from the delimiter. This is also called bit - oriented framing.

### i) SOURCE CODE:

```c
#include<stdio.h>
#include<string.h>
int main()
{
    char byts[500],sd,ed;
    printf("Enter characters to be stuffed: ");
    scanf("%s", byts);getchar();
    printf("Enter Starting Delimiter: ");
    scanf("%c", &sd);
    getchar();
    printf("Enter Ending Delimiter: ");
    scanf("%c", &ed);
    printf("%c ",sd);
    for(int i=0; i<strlen(byts); i++)
    {
        if(byts[i]==sd || byts[i]==ed)
            printf("%c%c",byts[i],byts[i]);
        else
            printf("%c",byts[i]);
    }
    printf(" %c",ed);
    return 0;
}
```

**Fixes applied:** `scanf("%s", &byts)` → `scanf("%s", byts)` (an array name already is the address; removes a compiler warning, no change in behaviour).

**OUTPUT:**

```text
Enter characters to be stuffed: goodday
Enter Starting Delimiter: y
Enter Ending Delimiter: o
y gooooddayy o
```

### ii) SOURCE CODE:

```c
#include<stdio.h>
#include<string.h>
void main()
{
    char bits[500];
    int count=0,i;
    printf("Enter the bits to stuffed : ");
    scanf("%s",bits);
    printf("01111110 ");
    for(i=0; i<strlen(bits); i++)
    {
        if(bits[i]=='1')
            count++;
        else
            count=0;
        printf("%c",bits[i]);
        if(count==5)
        {
            printf("0");
            count=0;
        }
    }
    printf(" 01111110");
}
```

**Fixes applied:** `scanf("%s",&bits)` → `scanf("%s",bits)` (warning only). Nothing else changed.

**OUTPUT:**

```text
Enter the bits to stuffed : 10111111001
01111110 101111101001 01111110
```

---

## 3) AIM: Write a program to implement data link layer framing method checksum

**DESCRIPTION:** In checksum error detection scheme, the data is divided into k segments each of m bits. In the sender's end the segments are added using 1's complement arithmetic to get the sum. The sum is complemented to get the checksum. The checksum segment is sent along with the data segments. At the receiver's end, all received segments are added using 1's complement arithmetic to get the sum. The sum is complemented. If the result is zero, the received data is accepted; otherwise discarded.

**SOURCE CODE:**

```c
#include <stdio.h>
void printCheckSum(int* b1,int* b2,int n)
{
    int temp[n],carry=0,i,t;
    for(i=n-1; i>=0; i--)
    {
        t=b1[i]+b2[i]+carry;
        temp[i]=t%2;
        carry=t/2;
    }
    if(carry)
    {
        for(i=n-1; i>=0; i--)
        {
            t=temp[i]+carry;
            temp[i]=t%2;
            carry=t/2;
        }
    }
    //print ans
    printf("1's Sum : ");
    for(i=0;i<n;i++)
        printf("%d",temp[i]);
    printf("\n");
    printf("Checksum: ");
    for(i=0;i<n;i++)
        printf("%d",!temp[i]);
}
int main()
{
    int i,n;
    char dup_bits1[100],dup_bits2[100];
    int bits1[100],bits2[100];
    printf("Enter length of bits:");
    scanf("%d",&n);
    printf("Enter Subnet 1:");
    scanf("%s",dup_bits1);
    for(i=0;i<n;i++)
        bits1[i]=dup_bits1[i]-'0';
    printf("Enter Subnet 2:");
    scanf("%s",dup_bits2);
    for(i=0;i<n;i++)
        bits2[i]=dup_bits2[i]-'0';
    printf("Subnet 1: %s\n",dup_bits1);
    printf("Subnet 2: %s\n",dup_bits2);
    printCheckSum(bits1,bits2,n);
    return 0;
}
```

**Fixes applied:**

- The original line `//print ans printf("1's Sum : ");` put the `printf` inside the `//` comment, so `1's Sum : ` was never printed. The comment and the `printf` are now on separate lines.
- `scanf("%s",&dup_bits1)` / `&dup_bits2` → `dup_bits1` / `dup_bits2` (warning only).

**OUTPUT:**

```text
Enter length of bits:8
Enter Subnet 1:11100101
Enter Subnet 2:10101111
Subnet 1: 11100101
Subnet 2: 10101111
1's Sum : 10010101
Checksum: 01101010
```

---

## 4) AIM: Write a program for Hamming code generation for error detection and correction

**DESCRIPTION:** In Computer Networks, Hamming code is used for the set of error-correction codes which may occur when the data is moved from the sender to the receiver. The hamming method corrects the error by finding the state at which the error has occurred. Redundant bits are extra binary bits that are generated and added to the information-carrying bits of data transfer to ensure that no bits were lost during the data transfer. The redundancy bits are placed at certain calculated positions to eliminate the errors and the distance between the two redundancy bits is called "Hamming Distance".

**SOURCE CODE:**

```c
#include <stdio.h>
#include <string.h>
#define is_even_parity 1
int binaryTodecimal(char num[])
{
    int i,decimal,mul=0;
    for(decimal=0,i=strlen(num)-1; i>=0; --i,++mul)
    {
        decimal = decimal + (num[i] - 48) * (1 << mul);
    }
    return decimal;
}
char Helper(char lst[])
{
    int count=0,i;
    for(i=0; i<=strlen(lst); i++)
        if(lst[i] == '1')
            count++;
    if(count%2 != 0)
    {
        if(is_even_parity)
            return '1';
        else
            return '0';
    }
    else
    {
        if(is_even_parity)
            return '0';
        else
            return '1';
    }
}
void GetHammingCode(char d[])
{
    char p1,p2,p4,p8;
    char arr1[10] = {d[0],d[2],d[3],d[5],d[6]};
    p1 = Helper(arr1);
    char arr2[10] = {d[0],d[1],d[3],d[4],d[6]};
    p2 = Helper(arr2);
    char arr3[10] = {d[3],d[4],d[5]};
    p4 = Helper(arr3);
    char arr4[10] = {d[0],d[1],d[2]};
    p8 = Helper(arr4);
    char Hcode[20] = {d[0],d[1],d[2],p8,d[3],d[4],d[5],p4,d[6],p2,p1};
    printf("Hamming Code For %s is %s\n", d, Hcode);
}
void IsCorrect(char l[11])
{
    char p1,p2,p4,p8;
    int error,i;
    char arr1[10] = {l[0],l[2],l[4],l[6],l[8],l[10]};
    p1 = Helper(arr1);
    char arr2[10] = {l[0],l[1],l[4],l[5],l[8],l[9]};
    p2 = Helper(arr2);
    char arr3[10] = {l[4],l[5],l[6],l[7]};
    p4 = Helper(arr3);
    char arr4[10] = {l[0],l[1],l[2],l[3]};
    p8 = Helper(arr4);
    char arr5[10] = {p8,p4,p2,p1};
    error = binaryTodecimal(arr5);
    if(error == 0)
        printf("Entered Hamming Code is Correct");
    else
    {
        if(l[11-error] == '1')
            l[11-error] = '0';
        else
            l[11-error] = '1';
        printf("Entered Hamming Code is Wrong\n");
        printf("Corrected Hamming Code is ");
        for(i=0;i<11;i++)
            printf("%c",l[i]);
    }
}
int main()
{
    char data[10];
    printf("Enter Data :");
    scanf("%s",data);
    GetHammingCode(data);
    char arr[11] = "10101101110";
    IsCorrect(arr);
}
```

**Fixes applied:** none to the code. The program implements a **Hamming (11,7)** code, so it must be given **exactly 7 data bits**. The manual's sample run used a 6-bit input (`110010`), which reads past the end of the data and prints a truncated 8-character "code" — that is why the manual's output looks wrong. The received word being checked is the hard-coded `10101101110` (it has a single-bit error, which the program locates and corrects).

**OUTPUT (as printed in the manual — 6-bit input):**

```text
Enter Data :110010
Hamming Code For 110010 is 11000101
Entered Hamming Code is Wrong
Corrected Hamming Code is 10101001110
```

**OUTPUT (verified run with a valid 7-bit input):**

```text
Enter Data :1100101
Hamming Code For 1100101 is 11000101100
Entered Hamming Code is Wrong
Corrected Hamming Code is 10101001110
```

---

## 5) AIM: Write a program to implement on a data set of characters the three CRC polynomials CRC 12, CRC 16 and CRC CCIP

**DESCRIPTION:** CRC method can detect a single burst of length n, since only one bit per column will be changed, a burst of length n+1 will pass undetected, if the first bit is inverted, the last bit is inverted and all other bits are correct. If the block is badly garbled by a long burst or by multiple shorter burst, the probability that any of the n columns will have the correct parity that is 0.5. so the probability of a bad block being expected when it should not be 2 power(-n). This scheme sometimes is known as Cyclic Redundancy Code.

**SOURCE CODE:**

```c
#include<stdio.h>
#include<string.h>
#define N strlen(g)
char t[28],cs[28],g[28];
int a,e,c,b;
void xor()
{
    for(c=1;c<N;c++)
        cs[c]=((cs[c]==g[c])?'0':'1');
}
void crc()
{
    for(e=0;e<N;e++)
        cs[e]=t[e];
    do
    {
        if(cs[0]=='1')
            xor();
        for(c=0;c<N-1;c++)
            cs[c]=cs[c+1];
        cs[c]=t[e++];
    }while(e<=a+N-1);
}
int main()
{
    int flag=0;
    do{
        printf("-----MENU ----\n");
        printf("1.Crc12\n2.Crc16\n3.Crc ccip\n4.Exit\n\nEnter your option :");
        scanf("%d",&b);
        switch(b)
        {
            case 1:strcpy(g,"1100000001111"); break;
            case 2:strcpy(g,"11000000000000101"); break;
            case 3:strcpy(g,"10001000000100001"); break;
            case 4:return 0;
            default:printf("Invalid option\n"); continue;
        }
        printf("Enter data:");
        scanf("%s",t);
        printf("Generating polynomial:%s\n",g);
        a=strlen(t);
        for(e=a;e<a+N-1;e++)
            t[e]='0';
        t[e]='\0';
        printf("Modified data is:%s\n",t);
        crc();
        printf("Checksum is:%s\n",cs);
        for(e=a;e<a+N-1;e++)
            t[e]=cs[e-a];
        printf("Final codeword is : %s\n",t);
        printf("Test error detection 0(yes) 1(no)?:");
        scanf("%d",&e);
        if(e==0)
        {
            do {
                printf("Enter the position where error is to be inserted:");
                scanf("%d",&e);
            }while(e==0||e>a+N-1);
            t[e-1]=(t[e-1]=='0')?'1':'0';
            printf("Erroneous data:%s\n",t);
        }
        crc();
        for(e=0;(e<N-1)&&(cs[e]!='1');e++);
        if(e<N-1)
            printf("Error detected\n\n");
        else
            printf("No error detected\n\n");
    }while(flag!=1);
}
```

**Fixes applied:**

- `#define N strlen(g) char t[28],cs[28],g[28];` was on a single line, which makes the `char` declaration part of the macro. Split into two lines.
- Added `t[e]='\0';` right after the zero-padding loop. Without it, leftover characters from a previous (longer) run stay after the padded data, so the *Modified data*, *Checksum* and *Final codeword* of a later run print one stale extra character (visible in the manual's third run, where the checksum and codeword have an extra trailing `0`).
- Added `default:printf("Invalid option\n"); continue;` to the menu `switch`, so a wrong menu choice no longer runs the CRC with an empty polynomial.

**OUTPUT (as printed in the manual):**

```text
-----MENU-----
1.Crc12
2.Crc16
3.Crc ccip
4.Exit

Enter your option :1
Enter data:110010101
Generating polynomial:1100000001111
Modified data is:110010101000000000000
Checksum is:011110000111
Final codeword is : 110010101011110000111
Test error detection 0(yes) 1(no)?:1
No error detected

-----MENU-----
1.Crc12
2.Crc16
3.Crc ccip
4.Exit

Enter your option :2
Enter data:111010101
Generating polynomial:11000000000000101
Modified data is:1110101010000000000000000
Checksum is:0000010011111110
Final codeword is : 1110101010000010011111110
Test error detection 0(yes) 1(no)?:1
No error detected

-----MENU-----
1.Crc12
2.Crc16
3.Crc ccip
4.Exit

Enter your option :3
Enter data:10101110
Generating polynomial:10001000000100001
Modified data is:101011100000000000000000
Checksum is:01010100001001000
Final codeword is : 1010111001010100001001000
Test error detection 0(yes) 1(no)?:1
No error detected

-----MENU-----
1.Crc12
2.Crc16
3.Crc ccip
4.Exit

Enter your option :4
```

> In the manual's third run the checksum/codeword carry one stale trailing `0` (the bug described above). With the fix, the same input gives `Checksum is:0101010000100100` and `Final codeword is : 101011100101010000100100`. Runs 1 and 2 are unchanged and match the manual exactly.

---

## 6) AIM: Write a program to implement Sliding Window protocol for Goback N

**DESCRIPTION:** Go – Back – N protocol provides for sending multiple frames before receiving the acknowledgment for the first frame. The frames are sequentially numbered and a finite number of frames. The maximum number of frames that can be sent depends upon the size of the sending window. If the acknowledgment of a frame is not received within an agreed upon time period, all frames starting from that frame are retransmitted.

**SOURCE CODE:**

```c
#include<stdio.h>
int main()
{
    int windowsize,sent=0,ack,i;
    printf("Enter window size :");
    scanf("%d",&windowsize);
    while(1)
    {
        for(i=0; i<windowsize; i++)
        {
            printf("Frame %d has been transmitted.\n",sent);
            sent++;
            if(sent == windowsize)
                break;
        }
        printf("\nPlease enter the last Acknowledgement received :");
        scanf("%d",&ack);
        if(ack == windowsize)
            break;
        else
            sent = ack;
    }
    return 0;
}
```

**Fixes applied:** none to the logic — only the mis-indented `else` was re-aligned under its `if`.

**OUTPUT:**

```text
Enter window size :8
Frame 0 has been transmitted.
Frame 1 has been transmitted.
Frame 2 has been transmitted.
Frame 3 has been transmitted.
Frame 4 has been transmitted.
Frame 5 has been transmitted.
Frame 6 has been transmitted.
Frame 7 has been transmitted.

Please enter the last Acknowledgement received :4
Frame 4 has been transmitted.
Frame 5 has been transmitted.
Frame 6 has been transmitted.
Frame 7 has been transmitted.

Please enter the last Acknowledgement received :7
Frame 7 has been transmitted.

Please enter the last Acknowledgement received :8
```

---

## 7) AIM: Write a program to implement Sliding Window Protocol for Selective repeat

**DESCRIPTION:** Selective Repeat protocol provides for sending multiple frames depending upon the availability of frames in the sending window, even if it does not receive acknowledgement for any frame in the interim. The maximum number of frames that can be sent depends upon the size of the sending window. Here, only the erroneous or lost frames are retransmitted, while the good frames are received and buffered. It uses two windows of equal size: a sending window that stores the frames to be sent and a receiving window that stores the frames receive by the receiver. The size is half the maximum sequence number of the frame.

**SOURCE CODE:**

```c
#include <stdio.h>
#include<stdlib.h>
#define no_of_packets 15
#define window_size 5
int main()
{
    int p,i=1,a,w,nac,ack;
    a=no_of_packets;
    w=window_size;
    printf("Transmitting begins...! No of Packets : %d\n",a);
    while(i<=a)
    {
        printf("Sending Packets from %d to %d\n",i,w+i-1);
        for(p=i; p<w+i; p++)
            printf("Transmitting Packet %d\n",p);
        nac = i+rand()%w;
        if(nac==i)
        {
            printf("Ack : %d\n",w+i);
            i=i+w;
            continue;
        }
        printf("NACK : %d\n",nac);
        printf("Sending Packet : %d\n",nac);
        printf("Ack : %d\n",nac+1);
        printf("Ack : %d\n",i+w);
        i = i + w;
    }
    return 0;
}
```

**Fixes applied:** none. (The NACK position comes from `rand()`, so the exact numbers in your output depend on the C library.)

**OUTPUT:**

```text
Transmitting begins...! No of Packets : 15
Sending Packets from 1 to 5
Transmitting Packet 1
Transmitting Packet 2
Transmitting Packet 3
Transmitting Packet 4
Transmitting Packet 5
NACK : 2
Sending Packet : 2
Ack : 3
Ack : 6
Sending Packets from 6 to 10
Transmitting Packet 6
Transmitting Packet 7
Transmitting Packet 8
Transmitting Packet 9
Transmitting Packet 10
NACK : 8
Sending Packet : 8
Ack : 9
Ack : 11
Sending Packets from 11 to 15
Transmitting Packet 11
Transmitting Packet 12
Transmitting Packet 13
Transmitting Packet 14
Transmitting Packet 15
NACK : 15
Sending Packet : 15
Ack : 16
Ack : 16
```

---

## 8) AIM: Write a program to implement Stop and Wait Protocol

**DESCRIPTION:** Here stop and wait means, whatever the data that sender wants to send, he sends the data to the receiver. After sending the data, he stops and waits until he receives the acknowledgment from the receiver. It is a data-link layer protocol which is used for transmitting the data over the noiseless channels. It provides unidirectional data transmission which means that either sending or receiving of data will take place at a time. It provides flow-control mechanism but does not provide any error control mechanism. The idea behind the usage of this frame is that when the sender sends the frame then he waits for the acknowledgment before sending the next frame.

**SOURCE CODE:**

```c
#include<stdio.h>
#include<stdlib.h>
int main()
{
    int i,n,r,a;
    n=5;
    printf("The No of Packets are : %d\n",n);
    for(i=1;i<=n;i++)
    {
        printf("The Packet Sent is %d\n",i);
        r=rand()%2;
        if(r==1)
        {
            a = rand()%2;
            if(a==1)
            {
                printf("Ack number : %d\n",i+1);
            }
            else
            {
                printf("NACK number : %d\n",i+1);
                i--;
            }
        }
        else
        {
            printf("Time Out..! Resend Packet\n");
            i--;
        }
    }
    return 0;
}
```

**Fixes applied:** added `return 0;` at the end of `main` (the original fell off the end of an `int main`). Because `rand()` is used without seeding, the sequence of ACK / NACK / time-out events depends on the C library.

**OUTPUT:**

```text
The No of Packets are : 5
The Packet Sent is 1
Ack number : 2
The Packet Sent is 2
Time Out..! Resend Packet
The Packet Sent is 2
Time Out..! Resend Packet
The Packet Sent is 2
NACK number : 3
The Packet Sent is 2
Time Out..! Resend Packet
The Packet Sent is 2
Time Out..! Resend Packet
The Packet Sent is 2
Time Out..! Resend Packet
The Packet Sent is 2
Time Out..! Resend Packet
The Packet Sent is 2
Ack number : 3
The Packet Sent is 3
Ack number : 4
The Packet Sent is 4
Ack number : 5
The Packet Sent is 5
NACK number : 6
The Packet Sent is 5
NACK number : 6
The Packet Sent is 5
NACK number : 6
The Packet Sent is 5
Time Out..! Resend Packet
The Packet Sent is 5
NACK number : 6
The Packet Sent is 5
Time Out..! Resend Packet
The Packet Sent is 5
NACK number : 6
The Packet Sent is 5
Time Out..! Resend Packet
The Packet Sent is 5
Ack number : 6
```

---

## 9) AIM: Write a program for congestion control using leaky bucket algorithm

**DESCRIPTION:** A state occurring in network layer when the message traffic is so heavy that it slows down network response time is called congestion. In leaky bucket algorithm, when host wants to send packet, packet is thrown into the bucket. The bucket leaks at a constant rate, meaning the network interface transmits packets at a constant rate. Bursty traffic is converted to a uniform traffic by the leaky bucket. In practice the bucket is a finite queue that outputs at a finite rate.

**SOURCE CODE:**

```c
#include<stdio.h>
int main()
{
    int no_of_queries, storage, output_pkt_size;
    int input_pkt_size, bucket_size, size_left;
    storage = 0;
    no_of_queries = 4;
    bucket_size = 10;
    input_pkt_size = 4;
    output_pkt_size = 1;
    for(int i=0; i<no_of_queries; i++)
    {
        size_left = bucket_size - storage;
        if(input_pkt_size <= size_left)
        {
            storage += input_pkt_size;
            printf("Buffer size: %d Out of bucket size: %d\n", storage, bucket_size);
        }
        else
        {
            printf("Packet loss: %d\n", (input_pkt_size-(size_left)));
            storage=bucket_size;
            printf("Buffer size: %d out of bucket size: %d\n", storage, bucket_size);
        }
        storage -= output_pkt_size;
    }
    return 0;
}
```

**Fixes applied:** none.

**OUTPUT:**

```text
Buffer size: 4 Out of bucket size: 10
Buffer size: 7 Out of bucket size: 10
Buffer size: 10 Out of bucket size: 10
Packet loss: 3
Buffer size: 10 out of bucket size: 10
```

---

## 10) AIM: Write a program to implement Dijkstra's algorithm to compute the Shortest path through a graph

**DESCRIPTION:** Dijkstra's Algorithm basically starts at the node that you choose (the source node) and it analyzes the graph to find the shortest path between that node and all the other nodes in the graph.

The algorithm keeps track of the currently known shortest distance from each node to the source node and it updates these values if it finds a shorter path. Once the algorithm has found the shortest path between the source node and another node, that node is marked as "visited" and added to the path. The process continues until all the nodes in the graph have been added to the path.

**SOURCE CODE:**

```c
#include<limits.h>
#include<stdio.h>
#include<stdbool.h>
// Number of vertices in the graph
#define V 9
int minDistance(int dist[], bool sptSet[])
{
    int min=INT_MAX,min_index;
    for(int v=0;v<V;v++)
        if(sptSet[v]==false && dist[v]<=min)
        {
            min=dist[v];
            min_index=v;
        }
    return min_index;
}
void printSolution(int dist[])
{
    printf("Vertex \t\t Distance from Source\n");
    for(int i=0;i<V;i++)
        printf("%d \t\t %d\n",i,dist[i]);
}
void dijkstra(int graph[V][V],int src)
{
    int dist[V];
    bool sptSet[V];
    for(int i=0;i<V;i++)
        dist[i]=INT_MAX,sptSet[i]=false;
    dist[src]=0;
    for(int count=0;count<V-1;count++)
    {
        int u=minDistance(dist,sptSet);
        sptSet[u]=true;
        for(int v=0;v<V;v++)
            if(!sptSet[v] && graph[u][v] && dist[u]!=INT_MAX && dist[u]+graph[u][v]<dist[v])
                dist[v]=dist[u]+graph[u][v];
    }
    printSolution(dist);
}
int main()
{
    int graph[V][V]={{0,4,0,0,0,0,0,8,0},{4,0,8,0,0,0,0,11,0},{0,8,0,7,0,4,0,0,2},
                     {0,0,7,0,9,14,0,0,0},{0,0,0,9,0,10,0,0,0},{0,0,4,14,10,0,2,0,0},
                     {0,0,0,0,0,2,0,1,6},{8,11,0,0,0,0,1,0,7}, {0,0,2,0,0,0,6,7,0}};
    dijkstra(graph,0);
    return 0;
}
```

**Fixes applied:**

- `minDistance`: the `if` had no braces, so only `min=dist[v];` was conditional and `min_index=v;` ran on every iteration (the function always returned the last vertex). Added `{ }` around both statements.
- `main`: `Int graph[V][V]` → `int graph[V][V]` (C is case-sensitive).

**OUTPUT:**

```text
Vertex           Distance from Source
0                0
1                4
2                12
3                19
4                21
5                11
6                9
7                8
8                14
```

---

## 11) AIM: Write a program to implement Distance vector routing algorithm by obtaining routing table at each node (Take an example subnet graph with weights indicating delay between nodes).

**DESCRIPTION:** In DVR, each router maintains a routing table. It contains only one entry for each router. It contains two parts - a preferred outgoing line to use for that destination and an estimate of time (delay). Tables are updated by exchanging the information with the neighbor's nodes. Each router knows the delay in reaching its neighbors (Ex – send echo request). Routers periodically exchange routing tables with each of their neighbors. It compares the delay in its local table with the delay in the neighbor's table and the cost of reaching that neighbor. If the path via the neighbor has a lower cost, then the router updates its local table to forward packets to the neighbor.

**SOURCE CODE:**

```c
#include<stdio.h>
struct node
{
    unsigned dist[20];
    unsigned from[20];
} rt[10];

int main()
{
    int costmat[20][20];
    int nodes,i,j,k,count=0;
    printf("Enter the number of nodes :");
    scanf("%d",&nodes);
    printf("Enter the cost matrix :\n");
    for(i=0;i<nodes;i++)
    {
        for(j=0;j<nodes;j++)
        {
            scanf("%d",&costmat[i][j]);
            costmat[i][i]=0;
            rt[i].dist[j]=costmat[i][j];
            rt[i].from[j]=j;
        }
    }
    do
    {
        count=0;
        for(i=0;i<nodes;i++)
        for(j=0;j<nodes;j++)
        for(k=0;k<nodes;k++)
        if(rt[i].dist[j]>costmat[i][k]+rt[k].dist[j])
        {
            rt[i].dist[j]=rt[i].dist[k]+rt[k].dist[j];
            rt[i].from[j]=k;
            count++;
        }
    }while(count!=0);
    for(i=0;i<nodes;i++)
    {
        printf("\nFor router %d :\n",i+1);
        for(j=0;j<nodes;j++)
        {
            printf("  Node %d via %d Distance %d\n",j+1,rt[i].from[j]+1,rt[i].dist[j]);
        }
    }
    return 0;
}
```

**Fixes applied:** none. (Enter a large value such as `999` for "no direct link".)

**OUTPUT:**

```text
Enter the number of nodes :3
Enter the cost matrix :
0 2 7
2 0 1
7 1 0

For router 1 :
   Node 1 via 1 Distance 0
   Node 2 via 2 Distance 2
   Node 3 via 2 Distance 3

For router 2 :
   Node 1 via 1 Distance 2
   Node 2 via 2 Distance 0
   Node 3 via 3 Distance 1

For router 3 :
   Node 1 via 2 Distance 3
   Node 2 via 2 Distance 1
   Node 3 via 3 Distance 0
```

> The first digit of the cost matrix is hard to read in the scan; the program forces the diagonal to 0 either way, so the result is identical.

---

## 12) AIM: Write a program to implement Broadcast tree by taking subnet of hosts.

**DESCRIPTION:** This technique is widely used because it is simple and easy to understand. The idea of this algorithm is to build a graph of the subnet with each node of the graph representing a router and each arc of the graph representing a communication line. To choose a route between a given pair of routers the algorithm just finds the broadcast between them on the graph

**SOURCE CODE:**

```c
#include<stdio.h>
struct ed
{
    int v1,v2,w;
}edj[20],temp;
int main()
{
    int i,j,n=0,s,d,par[20]={0},s1,d1;
    printf("Enter no of edges :");
    scanf("%d",&n);
    for(i=0;i<n;i++)
    {
        printf("Enter the node1,node2,Weight :");
        scanf("%d %d %d",&edj[i].v1,&edj[i].v2,&edj[i].w);
        par[i]=0;
    }
    for(i=0;i<n;i++)
    {
        for(j=0;j<=i;j++)
            if(edj[j].w>edj[i].w)
            {
                temp=edj[i];
                edj[i]=edj[j];
                edj[j]=temp;
            }
    }
    printf("\nENTERED VALUES\n");
    for(i=0;i<n;i++)
        printf("%d %d %d\n",edj[i].v1,edj[i].v2,edj[i].w);
    printf("\nBROADCAST TREE FOR THE GIVEN GRAPH\n");
    for(i=0;i<n;i++)
    {
        s=edj[i].v1;
        d=edj[i].v2; s1=s;
        d1=d;
        while(par[s1]>0)
            s1=par[s1];
        while(par[d1]>0)
            d1=par[d1];
        if(s1!=d1)
        {
            par[d1]=s1;
            printf("%d %d %d\n",s,d,edj[i].w);
        }
    }
    return 0;
}
```

**Fixes applied:**

- `par[20]` → `par[20]={0}`: only `par[0..n-1]` were being zeroed, but `par` is indexed by *node number* (e.g. nodes 5 and 6 in the sample with only 4 edges), so uninitialised values were being read.
- `par[d]=s;` → `par[d1]=s1;`: the union step must link the two component **roots** (`d1`, `s1`), not the raw end-points. With the original line, an edge such as `3-2` after `1-2` overwrote node 2's parent and broke the component, letting a cycle through (e.g. edges `1 2 1`, `3 2 2`, `1 3 3` produced a 3-edge "tree"). Node numbers must be 1 or higher.
- Added `return 0;` at the end of `main`.

**OUTPUT:**

```text
Enter no of edges :4
Enter the node1,node2,Weight :4 6 2
Enter the node1,node2,Weight :3 5 7
Enter the node1,node2,Weight :2 4 1
Enter the node1,node2,Weight :6 3 5

ENTERED VALUES
2 4 1
4 6 2
6 3 5
3 5 7

BROADCAST TREE FOR THE GIVEN GRAPH
2 4 1
4 6 2
6 3 5
3 5 7
```

---

## 13. Use Wireshark to Capture, Filter and Inspect Packets

*[Screenshot: Wireshark packet list (columns No., Time, Source, Destination, Protocol, Length, Info) showing TLSv1.2 "Encrypted Alert", TCP, ARP ("Who has 192.168.29.250? Tell…", "192.168.29.250 is at 7c:5c:…") and "Application Data" rows, with the detail pane showing "Frame 4650: 54 bytes on wire (432 bits), 54 bytes captured (432 bits) on interface 0", Ethernet II, Internet Protocol Version 4 (Src: 192.168.29.250, Dst: 23.92.23.135) and TCP (Src Port: 60424, Dst Port: 443).]*

Wireshark, a network analysis tool formerly known as Ethereal, captures packets in real time and display them in human-readable format. Wireshark includes filters, color coding, and other features that let you dig deep into network traffic and inspect individual packets.

### Capturing Packets

After downloading and installing Wireshark, you can launch it and double-click the name of a network interface under Capture to start capturing packets on that interface. For example, if you want to capture traffic on your wireless network, click your wireless interface. You can configure advanced features by clicking Capture > Options, but this isn't necessary for now.

*[Screenshot: "The Wireshark Network Analyzer" start screen — menu bar (File, Edit, View, Go, Capture, Analyze, Statistics, Telephony, Wireless, Tools, Help), "Welcome to Wireshark", "Capture … using this filter: Enter a capture filter …", and the interface list: VirtualBox Host-Only Network, Wi-Fi (highlighted), VMware Network Adapter VMnet…, Ethernet 2, VMware Network Adapter VMnet1, Ethernet.]*

ADVERTISEMENT
As soon as you click the interface's name, you'll see the packets start to appear in real time. Wireshark captures each packet sent to or from your system.

*[Screenshot: "Capturing from Wi-Fi" — live packet list with TLSv1.2 / TCP rows, detail pane for "Frame 2032: 74 bytes on wire (592 bits), 74 bytes captured (592 bits) on interface 0" (Ethernet II, Internet Protocol Version 6, Transmission Control Protocol Src Port: 58841, Dst Port: 443), hex dump pane, and status bar "Wi-Fi: <live capture in progress>  Packets: 2422 · Displayed: 2422 (100.0%)".]*

Click the red "Stop" button near the top left corner of the window when you want to stop capturing traffic.

*[Screenshot: "Capturing from Wi-Fi" with the Stop button highlighted; packet list shows frame 1 ICMPv6 "Router Advert…", frame 2 UDP, frames 3–5 TCP; detail pane: "Frame 2: 126 bytes on wire (1008 bits), 126 bytes captured (1008 bits) on interface 0".]*

### Color Coding

Wireshark uses colors to help you identify the types of traffic at a glance. By default, light purple is TCP traffic, light blue is UDP traffic, and black identifies packets with errors—for example, they could have been delivered out of order.

To view exactly what the color codes mean, click View > Coloring Rules. You can also customize and modify the coloring rules from here, if you like.

*[Screenshot: "Wireshark · Coloring Rules · Default" dialog listing Name / Filter pairs — Bad TCP (`tcp.analysis.flags && !tcp.analysis.window_update`), HSRP State Change (`hsrp.state != 8 && hsrp.state != 16`), Spanning Tree Topology Change (`stp.type == 0x80`), OSPF State Change (`ospf.msg != 1`), ICMP errors (`icmp.type eq 3 || icmp.type eq 4 || icmp.type eq …`), ARP (`arp`), ICMP (`icmp || icmpv6`), TCP RST (`tcp.flags.reset eq 1`), SCTP ABORT (`sctp.chunk_type eq ABORT`), TTL low or unexpected, Checksum Errors (`eth.fcs.status=="Bad" || ip.checksum.status==…`).]*

### Sample Captures

If there's nothing interesting on your own network to inspect, Wireshark's wiki has you covered. The wiki contains a page of sample capture files that you can load and inspect. Click File > Open in Wireshark and browse for your downloaded file to open one.

[You can] also save your own captures in Wireshark and open them later. Click File > Save to save your captured packets.

*[Screenshot: Wireshark "File" menu — Open (Ctrl+O), Open Recent, Merge…, Import from Hex Dump…, Close (Ctrl+W), Save (Ctrl+S), Save As… (Ctrl+Shift+S).]*

### Filtering Packets

*[Screenshot: display filter bar containing `dns`, showing four DNS "Standard query" packets (Nos. 305–308).]*

You can also click Analyze > Display Filters to choose a filter from among the default filters included in Wireshark. From here, you can add your own custom filters and save them to easily access them in the future.

For more information on Wireshark's display filtering language, read the [Building display filter expressions](https://www.wireshark.org/docs/wsug_html_chunked/ChWorkBuildDisplayFilterSection.html) page in the official Wireshark documentation.

*[Screenshot: "Wireshark · Display Filters" dialog:]*

| Name | Filter |
|---|---|
| IPX only | `ipx` |
| TCP only | `tcp` |
| UDP only | `udp` |
| Non-DNS | `!(udp.port == 53 \|\| tcp.port == 53)` |
| TCP or UDP port is 80 (HTTP) | `tcp.port == 80 \|\| udp.port == 80` |
| HTTP | `http` |
| No ARP and no DNS | `not arp and !(udp.port == 53)` |
| Non-HTTP and non-SMTP to/from 192.0.2.1 | `ip.addr == 192.0.2.1 and not tcp.por…` |

Another interesting thing you can do is right-click a packet and select Follow > TCP Stream.

*[Screenshot: "Wireshark · Follow TCP Stream (tcp.stream eq 35)" window showing the conversation as ASCII (TLS handshake data, certificate text such as "login.live.com", "Symantec Corporation", "Symantec Class 3 EV SSL CA - G3"), with "Entire conversation (12 kB)", "Show and save data as ASCII", "Stream 35", and buttons Find Next, Filter Out This Stream, Print, Save as, Back, Close, Help.]*

Close the window and you'll find a filter has been applied automatically. Wireshark is showing you the packets that make up the conversation.

*[Screenshot: packet list filtered with `tcp.stream eq 35` showing TCP / TLSv1.2 "Client Hello" packets between 192.168.29.250 and 131.253.61.66; detail pane: "Frame 1078: 58 bytes on wire (464 bits), 58 bytes captured (464 bits) on interface 0".]*

### Inspecting Packets

Click a packet to select it and you can dig down to view its details.

*[Screenshot: expanded "Frame 1054: 66 bytes on wire (528 bits), 66 bytes captured (528 bits) on interface 0" — Interface id: 0 (\Device\NPF_{D32D7F0A-A9E8-44EE-B8DC-DFD58F65ABA7}), Encapsulation type: Ethernet (1), Arrival Time: Jun 9, 2017 12:40:04.140141000 Pacific Daylight Time, [Time shift for this packet: 0.000000000 seconds], Epoch Time: 1497037204.140141000 seconds; hex dump below; status bar "Packets: 8136 · Displayed: 21 (0.3%)".]*

You can also create filters from here — just right-click one of the details and use the Apply as Filter submenu to create a filter based on it.

*[Screenshot: right-click context menu on "Source Port: 60375" — Expand Subtrees (Shift+Right), Expand All (Ctrl+Right), Collapse All (Ctrl+Left), Apply as Column, **Apply as Filter** ▸ (Selected, Not Selected, …and Selected, …or Selected, …and not Selected), Prepare a Filter, Conversation Filter, Colorize with Filter, Follow.]*

Wireshark is an extremely powerful tool, and this tutorial is just scratching the surface of what you can do with it. Professionals use it to debug network protocol implementations, examine security problems and inspect network protocol internals.

---

## 14. How to Run a Simple Nmap Scan

*[Screenshot: nmap.org site — "Nmap Security Scanner" menu (Intro, Ref Guide, Install Guide, Download, Changelog, Book, Docs), "Security Lists" (Nmap Announce, Nmap Dev, Bugtraq, Full Disclosure, Pen-Test) and the "Introduction" page with links Intro, Reference Guide, Download, Changelog, Bug Reports, OS Detection, In the Movies.]*

**Step 1: Download the Nmap installer.** This can be found for free from the developer's website. It is highly recommended that you download directly from the developer to avoid any potential viruses or fake files. Downloading the Nmap installer includes Zenmap, the graphical interface for Nmap which makes it easy for newcomers to perform scans without having to learn command lines.

- The Zenmap program is available for Windows, Linux, and Mac OS X. You can find the installation files for all operating systems on the Nmap website.

*[Screenshot: "Nmap Setup — Choose Install Location" dialog, destination folder `C:\Program Files (x86)\Nmap`, space required 84.3 MB, buttons Back / Install / Cancel.]*

**Step 2: Install Nmap.** Run the installer once it is finished downloading. You will be asked which components you would like to install. In order to get the full benefit of Nmap, keep all of these checked. Nmap will not install any adware or spyware.

*[Screenshot: Windows Start search for "zenmap" showing "Nmap - Zenmap GUI" as best match, with Open / Run as administrator / Open file location / Pin to Start / Pin to taskbar / Uninstall.]*

**Step 3: Run the "Nmap – Zenmap" GUI program.** If you left your settings at default during installation, you should be able to see an icon for it on your desktop. If not, look in your Start menu. Opening Zenmap will start the program.

*[Screenshot: Zenmap main window — Target `127.0.0.1`, Command `nmap -T4 -A -v 127.0.0.1`, Profile "Intense scan", with Hosts / Services panes and tabs Nmap Output, Ports / Hosts, Topology, Host Details.]*

**Step 4: Enter in the target for your scan.** The Zenmap program makes scanning a fairly simple process. The first step to running a scan is choosing your target. You can enter a domain (example.com), an IP address (127.0.0.1), a network (192.168.1.0/24), or a combination of those.

Depending on the intensity and target of your scan, running an Nmap scan may be against the terms of your internet service provider, and may land you in hot water. Always check your local laws and your ISP contract before performing Nmap scans on targets other than your own network.

*[Screenshot: Zenmap "Profile" drop-down listing Intense scan, Intense scan plus UDP, Intense scan, all TCP ports, Intense scan, no ping, Ping scan, Quick scan, Quick scan plus, Quick traceroute, Regular scan, Slow comprehensive scan.]*

**Step 5: Choose your Profile.** Profiles are preset groupings of modifiers that change what is scanned. The profiles allow you to quickly select different types of scans without having to type in the modifiers on the command line. Choose the profile that best fits your needs:[1]

- **Intense scan** - A comprehensive scan. Contains Operating System (OS) detection, version detection, script scanning, traceroute, and has aggressive scan timing. This is considered an intrusive scan.
- **Ping scan** - This scan simply detects if the targets are online, it does not scan any ports.
- **Quick scan** - This is quicker than a regular scan due to aggressive timing and only scanning select ports.
- **Regular scan** - This is the standard Nmap scan without any modifiers. It will return ping and return open ports on the target.

*[Screenshot: Zenmap with Profile "Quick scan", Command `nmap -T4 -F 127.0.0.1`, and the Scan button highlighted.]*

**Step 6: Click Scan to start scanning.** The active results of the scan will be displayed in the Nmap Output tab. The time the scan takes will depend on the scan profile you chose, the physical distance to the target, and the target's network configuration.

*[Screenshot: Zenmap Nmap Output for `nmap -T4 -F 127.0.0.1`:]*

```text
Starting Nmap 7.92 ( https://nmap.org ) at 2021-08-13 05:53 India Standard Time
Nmap scan report for localhost (127.0.0.1)
Host is up (0.0013s latency).
Not shown: 96 closed tcp ports (reset)
PORT     STATE SERVICE
 …/tcp   open  …
135/tcp  open  msrpc
445/tcp  open  microsoft-ds
5357/tcp open  wsdapi

Nmap done: 1 IP address (1 host up) scanned in 0.44 seconds
```

*(The scan screenshot is blurry; the first port line is not legible.)*

**Step 7: Read your results.** Once the scan is finished, you'll see the message "Nmap done" at the bottom of the Nmap Output tab. You can now check your results, depending on the type of scan you performed. All of the results will be listed in the main Nmap Output tab, but you can use the other tabs to get a better look at specific data.[2]

- **Ports/Hosts** - This tab will show the results of your port scan, including the services for those ports.
- **Topology** - This shows the traceroute for the scan you performed. You can see how many hops your data goes through to reach the target.
- **Host Details** - This shows a summary of your target learned through scans, such as the number of ports, IP addresses, hostnames, operating systems, and more.
- **Scans** - This tab stores the commands of your previously-run scans. This allows you to quickly re-scan with a specific set of parameters.

---

## 15. Operating System Detecting using Nmap Service and OS detection

Nmap is one of the most popular tools used for the enumeration of a targeted host. Nmap can use scans that provide the OS, version, and service detection for individual or multiple devices. Detection scans are critical to the enumeration process when conducting penetration testing of a network. It is important to know where vulnerable machines are located on the network so they can be fixed or replaced before they are attacked. Many attackers will use these scans to figure out what payloads would be most effective on a victim's device. The OS scan works by using the TCP/IP stack fingerprinting method. The services scan works by using the Nmap-service-probes database to enumerate details of services running on a targeted host.

### Detect OS and services

This is the command to scan and search for the OS (and the OS version) on a host. This command will provide valuable information for the enumeration phase of your network security assessment (if you only want to detect the operating system, type nmap -O 192.168.0.9):

```bash
nmap -A 192.168.0.9
```

**sniffers-12.jpg**

```text
root@EthicalHacks:~# nmap -A 192.168.0.9

Starting Nmap 7.12 ( https://nmap.org ) at 2016-07-23 21:49 PDT
Nmap scan report for 192.168.0.9
Host is up (0.000058s latency).
Not shown: 999 closed ports
PORT    STATE SERVICE VERSION
111/tcp open  rpcbind 2-4 (RPC #100000)
| rpcinfo:
|   program version   port/proto  service
|   100000  2,3,4       111/tcp   rpcbind
|   100000  2,3,4       111/udp   rpcbind
|   100024  1         46044/udp   status
|_  100024  1         54793/tcp   status
Device type: general purpose
Running: Linux 3.X|4.X
OS CPE: cpe:/o:linux:linux_kernel:3 cpe:/o:linux:linux_kernel:4
OS details: Linux 3.8 - 4.4
Network Distance: 0 hops

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 9.71 seconds
```

### Standard service detection

This is the command to scan for running service. Nmap contains a database of about 2,200 well-known services and associated ports. Examples of these services are HTTP (port 80), SMTP (port 25), DNS (port 53), and SSH (port 22):

```bash
nmap -sV 192.168.0.9
```

**sniffers-13.jpg**

```text
root@EthicalHacks:~# nmap -sV 192.168.0.9

Starting Nmap 7.12 ( https://nmap.org ) at 2016-07-23 21:50 PDT
Nmap scan report for 192.168.0.9
Host is up (0.0000020s latency).
Not shown: 999 closed ports
PORT    STATE SERVICE VERSION
111/tcp open  rpcbind 2-4 (RPC #100000)

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 6.78 seconds
```

### More aggressive service detection

This is the command for an aggressive scan. Usually, experienced hackers will not use this command because it is noisy and leaves a large footprint on the network. Most black hat hackers prefer to run as silently as possible:

```bash
nmap -sV --version-intensity 5 192.168.0.9
```

**sniffers-14.jpg**

```text
root@EthicalHacks:~# nmap -sV 192.168.0.9 --version intensity 5

Nmap version 7.12 ( https://nmap.org )
Platform: x86_64-pc-linux-gnu
Compiled with: liblua-5.2.4 openssl-1.0.2g libpcre-8.38 nmap-libpcap-1.7.3 nmap-libdnet-1.12 ipv6
Compiled without:
Available nsock engines: epoll poll select
```

### Lighter banner-grabbing detection

This is the command for a light scan. A hacker will often use a light scan such as this to remain undetected. This scan is far less noisy than an aggressive scan. Running silently and staying undetected gives the hacker a major advantage while conducting enumeration of targeted hosts:

```bash
nmap -sV --version-intensity 0 192.168.0.9
```

**sniffers-15.jpg**

```text
root@EthicalHacks:~# nmap -sV 192.168.0.9 --version intensity 0

Nmap version 7.12 ( https://nmap.org )
Platform: x86_64-pc-linux-gnu
Compiled with: liblua-5.2.4 openssl-1.0.2g libpcre-8.38 nmap-libpcap-1.7.3 nmap-libdnet-1.12 ipv6
Compiled without:
Available nsock engines: epoll poll select
```

Service and OS detection depend on different techniques to determine the operating system or service running on a certain port. A more aggressive service detection is useful if there are services running on unexpected ports, although the lighter version of the service will be much faster and leave less of a footprint. The lighter scan does not attempt to detect the service; it simply grabs the banner of the open service to determine what is running.

### Nmap output formats

**Save default output to file**

This command saves the output of a scan. With Nmap, you can save the scan output in different formats:

```bash
nmap -oN outputfile.txt 192.168.0.12
```

**sniffers-16.jpg**

```text
root@EthicalHacks:~# nmap -oN outputfile.txt 192.168.0.12

Starting Nmap 7.12 ( https://nmap.org ) at 2016-07-23 22:00 PDT
Nmap scan report for 192.168.0.12
Host is up (0.0000020s latency).
Not shown: 999 closed ports
PORT    STATE SERVICE
111/tcp open  rpcbind

Nmap done: 1 IP address (1 host up) scanned in 0.06 seconds
```

**Save in all formats**

This command allows you to save in all formats. The default format can also be saved to a file using a file redirect command, or > file. Using the -oN option allows the results to be saved, but also allows them to be viewed in the terminal as the scan is being conducted:

```bash
nmap -oA outputfile 192.168.0.12
```

**sniffers-17.jpg**

```text
root@EthicalHacks:~# nmap -oA outputfile.txt 192.168.0.12

Starting Nmap 7.12 ( https://nmap.org ) at 2016-07-23 22:02 PDT
Nmap scan report for 192.168.0.12
```

**Scan using a specific NSE script**

This command will search for a potential heartbleed attack. A Heartbleed attack exploits a vulnerability that is found in older, unpatched versions of OpenSSL:

```bash
nmap -sV -p 443 --script=ssl-heartbleed.nse 192.168.1.1
```

**sniffers-18.jpg**

```text
root@EthicalHacks:~# nmap -sV -p 443 -script=ssl-heartbleed.nse 192.168.0.13

Starting Nmap 7.12 ( https://nmap.org ) at 2016-07-27 23:43 PDT
Nmap scan report for 192.168.0.13
Host is up (0.0000035s latency).
PORT    STATE  SERVICE VERSION
443/tcp closed https

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 0.99 seconds
```

**Scan with a set of scripts**

This command is useful when searching for multiple types of attack. Using multiple scripts will save time and allow for better efficiency while monitoring the network. You can also use the following command to scan for heartbleed attacks:

```bash
nmap -sV -p 443 --script=ssl-heartbleed 192.168.0.13/24
```

It is important to keep an updated database of current scripts. To update the Nmap script database, type the command `nmap --script-updatedb`. The following screenshot demonstrates the screen you will see when you run this command:

**sniffers-19.png**

```text
root@kali:~# nmap --script-updatedb

Starting Nmap 7.40 ( https://nmap.org ) at 2017-03-09 15:32 EST
NSE: Updating rule database.
NSE: Script Database updated successfully.
Nmap done: 0 IP addresses (0 hosts up) scanned in 2.37 seconds
root@kali:~#
```

**Fixes applied to the commands:** the manual prints `-script=` and `nmap - -script-updatedb` (single dash / split dash). Nmap's long options need a double dash, so they are written as `--script=` and `--script-updatedb`. The screenshots above are transcribed exactly as they appear (including their typos such as `--version intensity` and the different target IPs); the corrected, working commands are the ones in the `bash` blocks. Only scan hosts/networks you own or are authorised to test.

---

## 16. Do the following using NS2 Simulator

### i. NS2 Simulator - Introduction

**AIM:** To study about NS2 simulator in detail.

**THEORY:** Network Simulator (Version 2), widely known as NS2, is simply an event driven simulation tool that has proved useful in studying the dynamic nature of communication networks. Simulation of wired as well as wireless network functions and protocols (e.g., routing algorithms, TCP, UDP) can be done using NS2. In general, NS2 provides users with a way of specifying such network protocols and simulating their corresponding behaviors. Due to its flexibility and modular nature, NS2 has gained constant popularity in the networking research community since its birth in 1989. Ever since, several revolutions and revisions have marked the growing maturity of the tool, thanks to substantial contributions from the players in the field. Among these are the University of California and Cornell University who developed the REAL network simulator,1 the foundation which NS is based on. Since 1995 the Defense Advanced Research Projects Agency (DARPA) supported development of NS through the Virtual Inter Network Testbed (VINT) project . Currently the National Science Foundation (NSF) has joined the ride in development. Last but not the least, the group of Researchers and developers in the community are constantly working to keep NS2 strong and versatile.

**BASIC ARCHITECTURE:**

*[Figure: a Tcl Simulation Script feeds the "NS2 Shell Executable Command (ns)". Inside it, Simulation Objects (C++) and Simulation Objects (OTcl) are linked by TclCL. The output is a Simulation Trace File, which is used by NAM (Animation) and Xgraph (Plotting).]*

NS2 provides users with an executable command ns which takes on input argument, the name of a Tcl simulation scripting file. Users are feeding the name of a Tcl simulation script (which sets up a simulation) as an input argument of an NS2 executable command ns.

In most cases, a simulation trace file is created, and is used to plot graph and/or to create animation. NS2 consists of two key languages: C++ and Object-oriented Tool Command Language (OTcl). While the C++ defines the internal mechanism (i.e., a backend) of the simulation objects, the OTcl sets up simulation by assembling and configuring the objects as well as scheduling discrete events (i.e., a frontend).

#### Tcl scripting

Tcl is a general purpose scripting language. [Interpreter]

- Tcl runs on most of the platforms such as Unix, Windows, and Mac.
- The strength of Tcl is its simplicity.
- It is not necessary to declare a data type for variable prior to the usage.

#### Basics of TCL

Syntax: `command arg1 arg2 arg3`

**Hello World!**

```tcl
puts stdout {Hello, World!}
```

Output: `Hello, World!`

**Variables**

```tcl
set a 5
set b $a
```

**Command Substitution**

```tcl
set len [string length foobar]
set len [expr [string length foobar] + 9]
```

*Fixes applied:* `puts stdout{Hello, World!}` needs a space before the braces (`puts stdout {Hello, World!}`). In the manual the "Variables" and "Command Substitution" columns were printed side by side on the same lines (`set a 5 set len [string length foobar]`); they are separated here into individual commands.

#### Wired TCL Script Components

- Create the event scheduler
- Open new files & turn on the tracing
- Create the nodes
- Setup the links
- Configure the traffic type (e.g., TCP, UDP, etc)
- Set the time of traffic generation (e.g., CBR, FTP)
- Terminate the simulation

#### NS Simulator Preliminaries.

1. Initialization and termination aspects of the ns simulator.
2. Definition of network nodes, links, queues and topology.
3. Definition of agents and of applications.
4. The nam visualization tool.
5. Tracing and random variables.

#### Initialization and Termination of TCL Script in NS-2

An ns simulation starts with the command

```tcl
set ns [new Simulator]
```

Which is thus the first line in the tcl script. This line declares a new variable as using the set command, you can call this variable as you wish, In general people declares it as ns because it is an instance of the Simulator class, so an object the code[new Simulator] is indeed the installation of the class Simulator using the reserved word new.

In order to have output files with data on the simulation (trace files) or files used for visualization (nam files), we need to create the files using —open command:

```tcl
#Open the Trace file
set tracefile1 [open out.tr w]
$ns trace-all $tracefile1

#Open the NAM trace file
set namfile [open out.nam w]
$ns namtrace-all $namfile
```

The above creates a dta trace file called out.tr and a nam visualization trace file called out.nam. Within the tcl script, these files are not called explicitly by their names, but instead by pointers that are declared above and called —tracefile1 and —namfile respectively. Remark that they begins with a # symbol. The second line open the file —out.tr to be used for writing, declared with the letter —w. The third line uses a simulator method called trace-all that have as parameter the name of the file where the traces will go.

**Define a "finish" procedure**

```tcl
proc finish { } {
    global ns tracefile1 namfile
    $ns flush-trace
    close $tracefile1
    close $namfile
    exec nam out.nam &
    exit 0
}
```

*Fixes applied:* Tcl commands are case-sensitive and lower-case: `Proc`→`proc`, `Close`→`close`, `Exec`→`exec`, `Exit`→`exit`; `lush-trace`→`flush-trace`; the wrapped line `Close` / `$tracefile1` is rejoined as `close $tracefile1`.

#### Definition of a network of links and nodes

The way to define a node is

```tcl
set n0 [$ns node]
```

Once we define several nodes, we can define the links that connect them. An example of a definition of a link is:

```tcl
$ns duplex-link $n0 $n2 10Mb 10ms DropTail
```

Which means that $n0 and $n2 are connected using a bi-directional link that has 10ms of propagationdelay and a capacity of 10Mb per sec for each direction.

To define a directional link instead of a bi-directional one, we should replace —duplex-link by —simplex-link.

In ns, an output queue of a node is implemented as a part of each link whose input is that node. Weshould also define the buffer capacity of the queue related to each link. An example would be:

```tcl
#set Queue Size of link (n0-n2) to 20
$ns queue-limit $n0 $n2 20
```

#### FTP over TCP

TCP is a dynamic reliable congestion control protocol. It uses Acknowledgements created by thedestination to know whether packets are well received.

There are number variants of the TCP protocol, such as Tahoe, Reno, NewReno, Vegas. The type ofagent appears in the first line:

```tcl
set tcp [new Agent/TCP]
```

The command `$ns attach-agent $n0 $tcp` defines the source node of the tcp connection.

The command `set sink [new Agent/TCPSink]` Defines the behavior of the destination node of TCPand assigns to it a pointer called sink.

```tcl
set sink [new Agent/TCPSink]
```

**#Setup a UDP connection**

```tcl
set udp [new Agent/UDP]
$ns attach-agent $n1 $udp
set null [new Agent/Null]
$ns attach-agent $n5 $null
$ns connect $udp $null
$udp set fid_ 2
```

*Fixes applied:* `Set udp` → `set udp`; `Agent /TCPSink` → `Agent/TCPSink`; the wrapped line `$ns attach-agent` / `$n1 $udp set null [new Agent/Null]` is really two commands (`$ns attach-agent $n1 $udp` and `set null [new Agent/Null]`); `$udp set fid_2` → `$udp set fid_ 2` (variable name and value are separate words).

**#setup a CBR over UDP connection**

The below shows the definition of a CBR application using a UDP agent

The command `$ns attach-agent $n4 $sink` defines the destination node. The command `$ns connect $tcp $sink` finally makes the TCP connection between the source and destination nodes.

```tcl
set cbr [new Application/Traffic/CBR]
$cbr attach-agent $udp
$cbr set packetSize_ 100
$cbr set rate_ 0.01Mb
$cbr set random_ false
```

*Fixes applied:* `$cbr set packetsize_ 100` → `$cbr set packetSize_ 100` (the NS2 variable is `packetSize_`; Tcl is case-sensitive).

TCP has many parameters with initial fixed defaults values that can be changed if mentioned explicitly. For example, the default TCP packet size has a size of 1000bytes.This can be changed to another value, say 552bytes, using the command `$tcp set packetSize_ 552`.

---

### Appendix (not in the manual): the fragments above assembled into one runnable script

The manual shows the pieces separately and never defines `n1`, `n4`, `n5`, the `ftp` application, the start/stop events or `$ns run`. The script below only stitches the manual's own commands together (with a simple topology) so you can save it as `example.tcl` and run `ns example.tcl`. It was **not executed** here (ns-2 is not installed in my environment), so treat it as a starting point.

```tcl
# --- initialization ---
set ns [new Simulator]
set tracefile1 [open out.tr w]
$ns trace-all $tracefile1
set namfile [open out.nam w]
$ns namtrace-all $namfile

# --- finish procedure ---
proc finish { } {
    global ns tracefile1 namfile
    $ns flush-trace
    close $tracefile1
    close $namfile
    exec nam out.nam &
    exit 0
}

# --- nodes and links (topology chosen for this example) ---
set n0 [$ns node]
set n1 [$ns node]
set n2 [$ns node]
set n4 [$ns node]
set n5 [$ns node]
$ns duplex-link $n0 $n2 10Mb 10ms DropTail
$ns duplex-link $n1 $n2 10Mb 10ms DropTail
$ns duplex-link $n2 $n4 10Mb 10ms DropTail
$ns duplex-link $n2 $n5 10Mb 10ms DropTail
$ns queue-limit $n0 $n2 20

# --- FTP over TCP: n0 -> n4 ---
set tcp [new Agent/TCP]
$ns attach-agent $n0 $tcp
set sink [new Agent/TCPSink]
$ns attach-agent $n4 $sink
$ns connect $tcp $sink
set ftp [new Application/FTP]
$ftp attach-agent $tcp

# --- CBR over UDP: n1 -> n5 ---
set udp [new Agent/UDP]
$ns attach-agent $n1 $udp
set null [new Agent/Null]
$ns attach-agent $n5 $null
$ns connect $udp $null
$udp set fid_ 2
set cbr [new Application/Traffic/CBR]
$cbr attach-agent $udp
$cbr set packetSize_ 100
$cbr set rate_ 0.01Mb
$cbr set random_ false

# --- schedule traffic and stop ---
$ns at 0.1 "$cbr start"
$ns at 1.0 "$ftp start"
$ns at 4.0 "$ftp stop"
$ns at 4.5 "$cbr stop"
$ns at 5.0 "finish"
$ns run
```
