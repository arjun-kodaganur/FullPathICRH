data = readmatrix("particlepath.csv");
%data1 = readmatrix("particlepath1.csv");

figure;
plot3(data(1:10:end,2),data(1:10:end,3),data(1:10:end,4))
hold on
%scatter3(data1(1:100:end,2), data1(1:100:end,3), data1(1:100:end,4), '*');
hold off;

figure;
plot(data(1:50:end,1),data(1:50:end,8));
hold on
%plot(data1(1:100:end,1), data1(1:100:end,8));
hold off;
