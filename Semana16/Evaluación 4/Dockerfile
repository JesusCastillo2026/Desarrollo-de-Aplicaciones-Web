FROM maven:3.9.9-eclipse-temurin-17 AS build
WORKDIR /workspace
COPY . .
RUN chmod +x mvnw
ARG MODULE
RUN ./mvnw -B -pl ${MODULE} -am package -DskipTests
ARG APP_JAR
RUN mkdir -p /app && cp /workspace/${MODULE}/target/${APP_JAR} /app/app.jar
FROM eclipse-temurin:17-jre
WORKDIR /app
COPY --from=build /app/app.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java","-jar","/app/app.jar"]

