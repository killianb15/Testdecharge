const swaggerJsdoc = require("swagger-jsdoc");

const options = {
  definition: {
    openapi: "3.0.0",
    info: {
      title: "BFD API",
      version: "1.0.0",
      description: "Simple REST API with Express and Swagger",
    },
    servers: [
      {
        url: `http://localhost:${process.env.PORT || 3000}`,
      },
    ],
    components: {
      schemas: {
        User: {
          type: "object",
          properties: {
            id: { type: "integer", example: 1 },
            first_name: { type: "string", example: "Jean" },
            last_name: { type: "string", example: "Dupont" },
            email: { type: "string", example: "jean.dupont@email.com" },
            created_at: { type: "string", format: "date-time" },
            updated_at: { type: "string", format: "date-time" },
          },
        },
        UserInput: {
          type: "object",
          required: ["first_name", "last_name", "email"],
          properties: {
            first_name: { type: "string", example: "Jean" },
            last_name: { type: "string", example: "Dupont" },
            email: { type: "string", example: "jean.dupont@email.com" },
          },
        },
      },
    },
  },
  apis: ["./routes/*.js"],
};

const swaggerSpec = swaggerJsdoc(options);

module.exports = swaggerSpec;
