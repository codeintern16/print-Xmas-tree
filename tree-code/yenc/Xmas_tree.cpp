                              /*
                               *
                              ***
                           *********
                             *****
                             ** **
                          2026.12.31
                          author:yenc
                              */
                      #include<iostream>  
                   /**/#include<chrono>/***/
                           const int
                        n=12, m =15;int
                     arr[n][m];using c=std
                  ::chrono::steady_clock;void
               t(int x,int y){for(int i=y;i>y-4;
            i--){if(((y-i)<<1)-x>0)break;arr[i][7-x
                     +((y-i)<<1)]+=1;arr[i
                  ][8+x -((y-i ) <<1)]-=1 ;}}
               inline void slp(int ms ){auto e=c
            ::now()+std:: chrono::milliseconds(ms);
         while(c::now()<e){}} int main(){while(1){for(
      int i=0;i<n;i++)for(int j=0;j<m;j++)arr[i][j]=0;for
              (int k=0;k<23;k++){if(k<5){}else if
           (k<12)t(k-5,10);else  if(k<18)t (k-12,7);
        else t(k-18,4);std::cout<<"\033[H\033[?25l";for
     (int i=0;i<n;i++){int x=0 ;for(int j=0 ;j<=m;j++){x+=
  arr[i][j];std::cout<<(j==m?'\n':(x?'^':((j>5&&j<9&&i>n-k&&i
                          >3)?'|':' '
                          )));}}}slp(
                          120 ) ; } }